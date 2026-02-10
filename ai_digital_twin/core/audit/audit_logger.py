import json
from datetime import datetime
from typing import Dict, Any
from loguru import logger

class AuditLogger:
    """
    Service for logging enterprise-grade audit trails.
    """
    def __init__(self, log_path: str = "logs/audit.log"):
        self.log_path = log_path

    def log_interaction(self, 
                        session_id: str, 
                        agent_name: str, 
                        user_input: str, 
                        agent_output: str, 
                        tool_calls: list = None,
                        metadata: Dict[str, Any] = None):
        
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "session_id": session_id,
            "agent_name": agent_name,
            "user_input": self._redact(user_input),
            "agent_output": self._redact(agent_output),
            "tool_calls": tool_calls or [],
            "metadata": metadata or {}
        }
        
        # In a real system, this would go to a database or a secure log aggregator
        logger.bind(audit=True).info(json.dumps(log_entry))
        
        # Simple file append for demonstration
        with open(self.log_path, "a") as f:
            f.write(json.dumps(log_entry) + "\n")

    def _redact(self, text: str) -> str:
        """
        Simple redaction for PII (placeholder).
        """
        # Example: redact emails
        import re
        return re.sub(r'[\w\.-]+@[\w\.-]+', '[REDACTED_EMAIL]', text)
