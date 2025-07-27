from shared.cosmos_db_utils import save_project_context, save_agent_memory

# Mock Project Context
project_context = {
    "project_id": "PRJ123",
    "project_name": "AI Agent POC",
    "phase": "execution",
    "stakeholders": [
        {"name": "Alice", "role": "Product Owner", "email": "alice@example.com"},
        {"name": "Bob", "role": "Tech Lead", "email": "bob@example.com"}
    ],
    "timeline": {
        "start_date": "2025-07-01",
        "end_date": "2025-10-30",
        "milestones": [
            {"name": "MVP Ready", "due_date": "2025-08-15"},
            {"name": "Beta Testing", "due_date": "2025-09-15"}
        ]
    },
    "budget": {
        "allocated": 50000,
        "spent": 12000,
        "currency": "USD"
    },
    "requirements": [
        {"id": "REQ001", "title": "Teams Integration", "status": "in-progress"},
        {"id": "REQ002", "title": "AI Search Setup", "status": "pending"}
    ],
    "risks": [
        {"id": "RISK01", "description": "API Rate Limits", "mitigation": "Caching"},
        {"id": "RISK02", "description": "Data Privacy Compliance", "mitigation": "Key Vault & RBAC"}
    ]
}

save_project_context(project_context)

# Mock Agent Memory
agent_memory = {
    "agent_id": "crystal_pm_001",
    "memory_type": "meeting",
    "content": {"meeting_summary": "Discussed timeline updates", "action_items": ["Update risk log"]},
    "project_id": "PRJ123",
    "tags": ["meeting", "timeline"]
}

save_agent_memory(agent_memory)
