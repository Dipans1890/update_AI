import os
from azure.cosmos import CosmosClient, PartitionKey
from dotenv import load_dotenv

# Load Cosmos DB credentials from .env
load_dotenv(os.path.join(os.path.dirname(__file__), "..", "config", ".env"))

COSMOS_URI = os.getenv("COSMOS_DB_URI")
COSMOS_KEY = os.getenv("COSMOS_DB_KEY")
DATABASE_NAME = "AgentData"
MEMORY_CONTAINER = "AgentMemory"
PROJECT_CONTAINER = "ProjectContext"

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

def save_agent_memory(memory_data: dict):
    """Save agent memory JSON into Cosmos DB"""
    memory_container.upsert_item(memory_data)
    print("✅ Agent memory saved")

def get_agent_memory(project_id: str):
    """Retrieve all memory items for a project"""
    query = f"SELECT * FROM c WHERE c.project_id = '{project_id}'"
    items = list(memory_container.query_items(query=query, enable_cross_partition_query=True))
    return items

def save_project_context(context_data: dict):
    """Save project context JSON into Cosmos DB"""
    project_container.upsert_item(context_data)
    print("✅ Project context saved")

def get_project_context(project_id: str):
    """Retrieve project context by project_id"""
    try:
        response = project_container.read_item(item=project_id, partition_key=project_id)
        return response
    except:
        print("❌ Project context not found")
        return None
