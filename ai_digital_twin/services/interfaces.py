from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from langchain_core.messages import BaseMessage

class ModelProvider(ABC):
    @abstractmethod
    async def generate(self, messages: List[BaseMessage], **kwargs) -> BaseMessage:
        pass

    @abstractmethod
    def get_model_name(self) -> str:
        pass

class KnowledgeService(ABC):
    @abstractmethod
    async def query(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    async def add_documents(self, documents: List[Dict[str, Any]]):
        pass
