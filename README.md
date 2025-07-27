# Autonomous AI Agents (Crystal & Cynthia)

This project provides two autonomous AI agents integrated with Microsoft Teams and Microsoft 365 ecosystem.

## Agents
- **Crystal** (Project Manager Agent)
- **Cynthia** (Business Analyst Agent)

## Core Technology Stack
- Azure AI Agent Service
- Azure AI Foundry
- Python 3.10+
- Microsoft 365 Agents SDK
- Azure Cosmos DB
- Azure AI Search
- Azure Active Directory for Authentication

## Integration
- Microsoft Teams (Meetings, Chat, Voice)
- SharePoint, Outlook, OneDrive, Power Platform

## Setup Instructions
1. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the `config/` folder with your Azure credentials:
```env
AZURE_CLIENT_ID=<your-client-id>
AZURE_CLIENT_SECRET=<your-client-secret>
AZURE_TENANT_ID=<your-tenant-id>
COSMOS_DB_URI=<cosmos-db-uri>
COSMOS_DB_KEY=<cosmos-db-key>
AI_SEARCH_ENDPOINT=<ai-search-endpoint>
AI_SEARCH_KEY=<ai-search-key>
```

4. Run agents locally for development:
```bash
python crystal/project_manager_agent.py
python cynthia/business_analyst_agent.py
```

5. Deploy using Azure DevOps Pipeline in `deployments/azure_pipeline.yml`

# Functional Requirements – Crystal & Cynthia Autonomous Agents

## FR-001 – Meeting Attendance Capabilities
**Description:**  
Agents must attend Microsoft Teams meetings as participants.

**Acceptance Criteria:**  
- ✅ Agents join meetings automatically when invited  
- ✅ Agents can speak and respond during meetings  
- ✅ Agents respond to direct mentions  
- ✅ Agents take meeting notes  
- ✅ Agents identify and track action items  

**Implementation Roadmap:**  
- Integrate Microsoft Graph API for meeting invites  
- Use Teams Bot Framework for voice/chat interaction  
- Store meeting notes in Cosmos DB  

---

## FR-002 – Contextual Project Communication
**Description:**  
Agents respond to chats within project contexts.

**Acceptance Criteria:**  
- ✅ Understand project-specific terminology  
- ✅ Access historical project data for context  
- ✅ Provide phase-relevant responses  
- ✅ Escalate complex issues to humans  

**Implementation Roadmap:**  
- Azure AI Search for context retrieval  
- Teams Chat API for responses  

---

## FR-003 – Autonomous Task Execution
**Description:**  
Agents perform PM/BA tasks without human intervention.

**Acceptance Criteria:**  
- ✅ Generate reports automatically  
- ✅ Update project documentation  
- ✅ Monitor metrics, alert anomalies  
- ✅ Prepare pre-meeting materials  

---

## FR-004 – Collaborative Intelligence
**Description:**  
Crystal & Cynthia collaborate effectively.

**Acceptance Criteria:**  
- ✅ Share relevant information between roles  
- ✅ Coordinate cross-functional tasks  
- ✅ Maintain consistent narratives  
- ✅ Avoid duplicate work  

---
### Current Mapping to Code

| Functional Requirement | Placeholder Code | Future Integration |
|------------------------|-----------------|--------------------|
| FR-001 Meeting Attendance | `shared/teams_graph_integration.py` | Microsoft Graph API & Teams Bot |
| FR-002 Project Chat | `shared/ms365_sdk_helpers.py` | Add AI Search + Chat API |
| FR-003 Tasks | `crystal/project_manager_agent.py`, `cynthia/business_analyst_agent.py` | Azure Functions for automation |
| FR-004 Collaboration | Shared Cosmos DB planned | Azure Service Bus pub/sub |
