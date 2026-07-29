from typing import Annotated, TypedDict, List, Union
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from app.config import settings
from app.reasoning.tools import tools, search_documents
from app.reasoning.citations import citation_enforcer
import json

class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], "The messages in the conversation"]
    context: List[dict]
    uncertainty_detected: bool

class NovaAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model=settings.MODEL_NAME, temperature=0, api_key=settings.OPENAI_API_KEY)
        self.llm_with_tools = self.llm.bind_tools(tools)
        
        workflow = StateGraph(AgentState)
        
        workflow.add_node("agent", self.call_model)
        workflow.add_node("action", self.call_tool)
        
        workflow.set_entry_point("agent")
        workflow.add_conditional_edges(
            "agent",
            self.should_continue,
            {
                "continue": "action",
                "end": END
            }
        )
        workflow.add_edge("action", "agent")
        
        self.app = workflow.compile()

    def should_continue(self, state: AgentState):
        messages = state['messages']
        last_message = messages[-1]
        if not last_message.tool_calls:
            return "end"
        else:
            return "continue"

    def call_model(self, state: AgentState):
        messages = state['messages']
        # System prompt for strict citations and uncertainty
        system_prompt = """You are the NovaCart AI Intelligence Agent. 
        You have access to enterprise data silos.
        
        CRITICAL RULES:
        1. Multi-hop reasoning: If a query requires multiple steps (e.g., finding an SKU first, then checking logs), perform them sequentially.
        2. Strict Citations: Every claim MUST cite the source file and ID if available from the tool output. 
           Format: [Source: filename, ID: id]
        3. Uncertainty Guardrails: If data is missing, conflicting (e.g., policy versions), or ambiguous, YOU MUST FLAG IT explicitly.
           Example: "NOTE: Detected conflicting refund policies v1 and v2. Version 2.0 is the active one."
        4. If you don't find enough info, say so. Do not hallucinate.
        """
        if not any(isinstance(m, HumanMessage) and m.content == system_prompt for m in messages):
             # For simplicity, we just ensure the LLM knows the rules via a system message if needed
             # In LangGraph, it's better to prepend it or use a persistent system message.
             pass
        
        response = self.llm_with_tools.invoke([AIMessage(content=system_prompt)] + messages)
        return {"messages": [response]}

    def call_tool(self, state: AgentState):
        messages = state['messages']
        last_message = messages[-1]
        tool_outputs = []
        new_context = state.get("context", [])
        
        for tool_call in last_message.tool_calls:
            if tool_call["name"] == "search_documents":
                result = search_documents.invoke(tool_call["args"])
                tool_outputs.append(ToolMessage(
                    tool_call_id=tool_call["id"],
                    content=json.dumps(result)
                ))
                new_context.extend(result)
        
        return {"messages": tool_outputs, "context": new_context}

    async def run(self, query: str):
        inputs = {"messages": [HumanMessage(content=query)], "context": [], "uncertainty_detected": False}
        final_state = await self.app.ainvoke(inputs)
        
        last_msg = final_state["messages"][-1].content
        uncertainty = citation_enforcer.detect_uncertainty(last_msg)
        citations = citation_enforcer.extract_citations(last_msg, final_state["context"])
        
        return {
            "answer": last_msg,
            "citations": citations,
            "uncertainty_detected": uncertainty,
            "reasoning_steps": [m.content for m in final_state["messages"] if isinstance(m, AIMessage) or isinstance(m, ToolMessage)]
        }

nova_agent = NovaAgent()
