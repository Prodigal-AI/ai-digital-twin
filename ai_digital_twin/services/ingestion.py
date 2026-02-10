import os
from typing import List, Dict, Any
from pathlib import Path
from langchain_community.document_loaders import UnstructuredFileLoader, WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from ai_digital_twin.services.interfaces import KnowledgeService
from loguru import logger

class IngestionEngine:
    """
    Advanced data ingestion engine supporting multiple formats.
    """
    def __init__(self, knowledge_service: KnowledgeService):
        self.knowledge_service = knowledge_service
        self.text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)

    async def ingest_file(self, file_path: str):
        """Ingests a local file (PDF, Docx, etc.)"""
        logger.info(f"Ingesting file: {file_path}")
        loader = UnstructuredFileLoader(file_path)
        docs = loader.load()
        chunks = self.text_splitter.split_documents(docs)
        
        # In a real app, map Chunk to Dict and add to KnowledgeService
        # self.knowledge_service.add_documents(...)
        logger.info(f"Successfully chunked {file_path} into {len(chunks)} fragments.")

    async def ingest_url(self, url: str):
        """Ingests content from a URL."""
        logger.info(f"Ingesting URL: {url}")
        loader = WebBaseLoader(url)
        docs = loader.load()
        chunks = self.text_splitter.split_documents(docs)
        logger.info(f"Successfully chunked URL into {len(chunks)} fragments.")
