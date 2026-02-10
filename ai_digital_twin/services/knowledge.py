from typing import List, Dict, Any
from ai_digital_twin.services.interfaces import KnowledgeService
from langchain_openai import OpenAIEmbeddings
from langchain_postgres.vectorstores import PGVector
import os

class PostgresKnowledgeService(KnowledgeService):
    """
    A concrete implementation of KnowledgeService using PGVector.
    """
    def __init__(self, connection_string: str, collection_name: str = "twin_knowledge"):
        self.connection_string = connection_string
        self.embeddings = OpenAIEmbeddings()
        self.vector_store = PGVector(
            embeddings=self.embeddings,
            connection=self.connection_string,
            collection_name=collection_name,
            use_jsonb=True
        )

    async def query(self, text: str, limit: int = 5) -> List[Dict[str, Any]]:
        results = await self.vector_store.asimilarity_search(text, k=limit)
        return [
            {"content": doc.page_content, "metadata": doc.metadata}
            for doc in results
        ]

    async def add_documents(self, documents: List[Dict[str, Any]]):
        # Placeholder for document processing logic
        # In a real system, you'd convert Dict to langchain.Document
        pass
