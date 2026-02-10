from typing import List
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage
from ai_digital_twin.services.interfaces import ModelProvider

class OpenAIModelProvider(ModelProvider):
    def __init__(self, model_name: str, api_key: str):
        self.model_name = model_name
        self.llm = ChatOpenAI(model=model_name, api_key=api_key)

    async def generate(self, messages: List[BaseMessage], **kwargs) -> BaseMessage:
        return await self.llm.ainvoke(messages, **kwargs)

    def get_model_name(self) -> str:
        return self.model_name
