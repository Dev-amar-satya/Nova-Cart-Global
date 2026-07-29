import re
from typing import List, Dict, Any, Tuple

class CitationEnforcer:
    @staticmethod
    def extract_citations(text: str, context: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Matches text content back to source metadata to ensure integrity.
        """
        citations = []
        # In a real scenario, this would be more complex, 
        # possibly asking the LLM to output [Doc ID] markers.
        # For this prototype, we'll collect all metadata from context used.
        for item in context:
            citations.append(item["metadata"])
        return citations

    @staticmethod
    def detect_uncertainty(text: str) -> bool:
        uncertainty_keywords = [
            "uncertain", "unclear", "conflicting", "missing", "don't know", 
            "no information", "contradiction", "deprecated", "outdated"
        ]
        return any(keyword in text.lower() for keyword in uncertainty_keywords)

citation_enforcer = CitationEnforcer()
