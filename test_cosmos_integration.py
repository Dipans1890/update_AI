from shared.models import AgentMemory
from shared.cosmos_db_utils import save_agent_memory, get_agent_memory

# ✅ Create a dummy memory record
memory = AgentMemory(
    agent_id="test_agent",
    memory_type="meeting",
    content={"meeting_summary": "Discussed Azure integration."},
    project_id="PRJ_TEST",
    tags=["meeting", "azure"]
)

# ✅ Save into Cosmos DB
save_agent_memory(memory.__dict__)

# ✅ Retrieve all memories for this project
memories = get_agent_memory("PRJ_TEST")
print("Retrieved Memories:", memories)
