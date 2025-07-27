import os
import json
from dotenv import load_dotenv

# Load environment
env_path = os.path.join(os.path.dirname(__file__), "..", "config", ".env.dev")  # default dev
load_dotenv(env_path)

COSMOS_URI = os.getenv("COSMOS_DB_URI")
COSMOS_KEY = os.getenv("COSMOS_DB_KEY")
DATABASE_NAME = "AgentData"
MEMORY_CONTAINER = "AgentMemory"
PROJECT_CONTAINER = "ProjectContext"

# Local fallback directory
LOCAL_DB_DIR = "local_mock_db"
os.makedirs(LOCAL_DB_DIR, exist_ok=True)

# Flag for Azure mode
USE_AZURE = bool(COSMOS_URI and COSMOS_KEY)

if USE_AZURE:
    try:
        from azure.cosmos import CosmosClient, PartitionKey
        
        # Initialize Cosmos DB client
        client = CosmosClient(COSMOS_URI, credential=COSMOS_KEY)
        database = client.create_database_if_not_exists(DATABASE_NAME)

        # Create containers if not exist
        memory_container = database.create_container_if_not_exists(
            id=MEMORY_CONTAINER,
            partition_key=PartitionKey(path="/project_id"),
            offer_throughput=400
        )

        project_container = database.create_container_if_not_exists(
            id=PROJECT_CONTAINER,
            partition_key=PartitionKey(path="/project_id"),
            offer_throughput=400
        )
        print("✅ Using Azure Cosmos DB")
    except Exception as e:
        print("⚠️ Failed to connect to Azure Cosmos DB, switching to Local Mode:", e)
        USE_AZURE = False
else:
    print("⚠️ No Cosmos DB credentials found → Running in LOCAL MODE")

# =========================
# Local JSON Helper
# =========================
def _get_local_file(project_id, data_type="memory"):
    return os.path.join(LOCAL_DB_DIR, f"{project_id}_{data_type}.json")

def _save_local(project_id, data, data_type="memory", append=True):
    file_path = _get_local_file(project_id, data_type)
    if append and os.path.exists(file_path):
        with open(file_path, "r") as f:
            existing = json.load(f)
    else:
        existing = []
    if append:
        existing.append(data)
    else:
        existing = data
    with open(file_path, "w") as f:
        json.dump(existing, f, indent=2)

def _load_local(project_id, data_type="memory"):
    file_path = _get_local_file(project_id, data_type)
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            return json.load(f)
    return [] if data_type == "memory" else None

# =========================
# Save / Get Agent Memory
# =========================
def save_agent_memory(memory_data: dict):
    """Save agent memory JSON"""
    if USE_AZURE:
        memory_container.upsert_item(memory_data)
        print("✅ Agent memory saved to Cosmos DB")
    else:
        project_id = memory_data.get("project_id", "default")
        _save_local(project_id, memory_data, "memory", append=True)
        print(f"✅ Agent memory saved locally for project {project_id}")

def get_agent_memory(project_id: str):
    """Retrieve all memory items for a project"""
    if USE_AZURE:
        query = f"SELECT * FROM c WHERE c.project_id = '{project_id}'"
        items = list(memory_container.query_items(query=query, enable_cross_partition_query=True))
        return items
    else:
        return _load_local(project_id, "memory")

# =========================
# Save / Get Project Context
# =========================
def save_project_context(context_data: dict):
    """Save project context JSON"""
    if USE_AZURE:
        project_container.upsert_item(context_data)
        print("✅ Project context saved to Cosmos DB")
    else:
        project_id = context_data.get("project_id", "default")
        # Project context is a single object, not an array
        _save_local(project_id, context_data, "context", append=False)
        print(f"✅ Project context saved locally for project {project_id}")

def get_project_context(project_id: str):
    """Retrieve project context by project_id"""
    if USE_AZURE:
        try:
            return project_container.read_item(item=project_id, partition_key=project_id)
        except:
            print("❌ Project context not found in Cosmos DB")
            return None
    else:
        return _load_local(project_id, "context")
