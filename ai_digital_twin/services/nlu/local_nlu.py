from typing import Dict, Any, List, Optional
import re
from pydantic import BaseModel

class NLUResult(BaseModel):
    intent: str
    confidence: float
    slots: Dict[str, Any] = {}

class LocalNLU:
    """
    Local NLU for fast-path intent detection and slot extraction.
    Uses regex and rule-based logic for low latency.
    """
    def __init__(self):
        self.intent_rules = {
            "cancel": [r"cancel", r"stop", r"exit", r"nevermind"],
            "confirm": [r"yes", r"sure", r"confirm", r"proceed"],
            "deny": [r"no", r"don't", r"stop"],
            "repeat": [r"repeat", r"say again", r"pardon"],
        }

    def detect_intent(self, text: str) -> NLUResult:
        text = text.lower()
        for intent, patterns in self.intent_rules.items():
            for pattern in patterns:
                if re.search(pattern, text):
                    return NLUResult(intent=intent, confidence=0.9, slots={})
        
        return NLUResult(intent="fallback_llm", confidence=0.1, slots={})

    def extract_slots(self, text: str, intent: str) -> Dict[str, Any]:
        # Placeholder for slot extraction
        return {}
