from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class ToolConfig(BaseModel):
    name: str
    description: str
    parameters: Dict[str, Any] = Field(default_factory=dict)
    permissions: List[str] = Field(default_factory=list)

class PolicyConfig(BaseModel):
    name: str
    type: str
    rules: List[Dict[str, Any]] = Field(default_factory=list)

class AgentConfig(BaseModel):
    name: str
    persona: str
    tools: List[str] = Field(default_factory=list)
    policies: List[str] = Field(default_factory=list)
    knowledge_scope: List[str] = Field(default_factory=list)
    model_provider: str = "openai"
    model_name: str = "gpt-4-turbo-preview"
    metadata: Dict[str, Any] = Field(default_factory=dict)
