import pytest
from shared.cosmos_db_utils import save_agent_memory

def test_save_agent_memory(monkeypatch):
    called = {}
    
    # Mock container.upsert_item
    class MockContainer:
        def upsert_item(self, data):
            called['saved'] = data
    
    # Mock memory_container to avoid real Cosmos DB call
    monkeypatch.setattr("shared.cosmos_db_utils.memory_container", MockContainer())
    
    test_data = {"project_id": "TEST123", "content": {"msg": "Hello"}}
    save_agent_memory(test_data)
    
    assert called['saved']['project_id'] == "TEST123"
