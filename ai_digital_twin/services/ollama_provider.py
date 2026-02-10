from typing import List, Dict, Any
from langchain_community.chat_models import ChatOllama
from langchain_core.messages import BaseMessage
from ai_digital_twin.services.interfaces import ModelProvider

class OllamaModelProvider(ModelProvider):
    """
    Local LLM provider using Ollama.
    """
    def __init__(self, model_name: str = "llama3", base_url: str = "http://localhost:11434"):
        self.model_name = model_name
        self.llm = ChatOllama(model=model_name, base_url=base_url)

    async def generate(self, messages: List[BaseMessage], **kwargs) -> BaseMessage:
        return await self.llm.ainvoke(messages, **kwargs)

    def get_model_name(self) -> str:
        return self.model_name
