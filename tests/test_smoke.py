import pytest
from blind_analysis import BlindExtractionAgent, BlindEvaluationAgent
from blind_analysis.schemas import BlindQualitativeExtractionSchema, BlindQualitativeEvaluationSchema

def test_smoke_import():
    assert BlindExtractionAgent is not None
    assert BlindEvaluationAgent is not None
    assert BlindQualitativeExtractionSchema is not None
    assert BlindQualitativeEvaluationSchema is not None

class MockClient:
    def generate_structured_content(self, prompt, schema, cached_content=None):
        return None

def test_agent_instantiation():
    client = MockClient()
    extraction_agent = BlindExtractionAgent(client)
    evaluation_agent = BlindEvaluationAgent(client)
    assert extraction_agent.client == client
    assert evaluation_agent.client == client
