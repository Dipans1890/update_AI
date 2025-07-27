from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any

@dataclass
class AgentMemory:
    agent_id: str
    memory_type: str  # conversation, task, project, meeting
    content: Dict[str, Any]
    project_id: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    tags: List[str] = field(default_factory=list)
    retention_policy: str = "retain_90_days"

@dataclass
class Stakeholder:
    name: str
    role: str
    email: str

@dataclass
class Requirement:
    id: str
    title: str
    status: str

@dataclass
class Risk:
    id: str
    description: str
    mitigation: str

@dataclass
class ProjectContext:
    project_id: str
    project_name: str
    phase: str  # planning, execution, monitoring, closing
    stakeholders: List[Stakeholder]
    timeline: Dict[str, Any]
    budget: Dict[str, Any]
    requirements: List[Requirement]
    risks: List[Risk]
