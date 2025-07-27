import pytest
from crystal.project_manager_agent import CrystalProjectManagerAgent

def test_create_project_status_report(monkeypatch):
    agent = CrystalProjectManagerAgent()
    
    # Mock print to capture output
    called = {}
    def mock_print(msg):
        called['output'] = msg
    
    monkeypatch.setattr("builtins.print", mock_print)
    
    agent.create_project_status_report("PRJ123", "weekly")
    
    assert "PRJ123" in called['output']
    assert "weekly" in called['output']
