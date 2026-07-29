import pytest
from app.reasoning.citations import citation_enforcer

def test_uncertainty_detection():
    text_with_uncertainty = "The information is conflicting between v1 and v2."
    text_without_uncertainty = "The order was delivered on time."
    
    assert citation_enforcer.detect_uncertainty(text_with_uncertainty) == True
    assert citation_enforcer.detect_uncertainty(text_without_uncertainty) == False

def test_citation_extraction():
    context = [{"metadata": {"source": "orders.json"}}, {"metadata": {"source": "warehouse.txt"}}]
    citations = citation_enforcer.extract_citations("test", context)
    assert len(citations) == 2
    assert citations[0]["source"] == "orders.json"
