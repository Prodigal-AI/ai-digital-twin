import json
from datetime import datetime
from typing import Dict, Any, List
from loguru import logger
import os

class AuditLogger:
    def __init__(self, log_path: str = "logs/audit.jsonl"):
        self.log_path = log_path
        os.makedirs(os.path.dirname(self.log_path), exist_ok=True)
        
        # Configure loguru to handle structured JSON for the audit file
        logger.add(
            self.log_path, 
            format="{message}", 
            level="INFO", 
            filter=lambda record: record["extra"].get("audit") is True
        )

    def log_interaction(
        self,
        session_id: str,
        agent_name: str,
        user_input: str,
        agent_output: str,
        tool_calls: List[Dict[str, Any]] = None,
        metadata: Dict[str, Any] = None
    ):
        """
        Logs a single interaction in structured JSON-LD format.
        """
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "session_id": session_id,
            "agent_name": agent_name,
            "user_input": self._redact_pii(user_input),
            "agent_output": self._redact_pii(agent_output),
            "tool_calls": tool_calls or [],
            "metadata": metadata or {}
        }
        
        # Log via loguru with the 'audit' flag
        logger.bind(audit=True).info(json.dumps(log_entry))

    def _redact_pii(self, text: str) -> str:
        """
        Hyper-basic PII redaction (Email). 
        In production, use Presidio or similar.
        """
        if not text:
            return ""
        # Example: redact emails
        import re
        return re.sub(r'[\w\.-]+@[\w\.-]+', '[REDACTED_EMAIL]', text)
