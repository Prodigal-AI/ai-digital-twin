from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional, Union
from datetime import datetime
from enum import Enum

class ToolCallSchema(BaseModel):
    id: str
    name: str
    args: Dict[str, Any]

class ToolResultSchema(BaseModel):
    call_id: str
    output: Any
    status: str = "success"
    error: Optional[str] = None

class AgentRole(str, Enum):
    SUPERVISOR = "supervisor"
    WORKER = "worker"
    GUARD = "guard"

class AgentStateSchema(BaseModel):
    messages: List[Dict[str, Any]] = []
    next_agent: Optional[str] = None
    context: Dict[str, Any] = {}
    metadata: Dict[str, Any] = {}

class AuditEventSchema(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    session_id: str
    agent_name: str
    event_type: str
    data: Dict[str, Any]
    tags: List[str] = []
