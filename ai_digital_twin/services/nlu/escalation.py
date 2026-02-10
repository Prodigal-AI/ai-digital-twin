from ai_digital_twin.services.nlu.local_nlu import LocalNLU, NLUResult
from loguru import logger

class EscalationEngine:
    """
    Implements confidence-based escalation logic for routing between Local NLU and LLM.
    """
    def __init__(self, local_nlu: LocalNLU):
        self.local_nlu = local_nlu
        self.high_confidence_threshold = 0.85
        self.hybrid_threshold = 0.40

    def get_route(self, text: str) -> str:
        result = self.local_nlu.detect_intent(text)
        
        if result.confidence >= self.high_confidence_threshold:
            logger.info(f"Local Fast-Path: Intent='{result.intent}' (Conf={result.confidence})")
            return "local"
        elif result.confidence >= self.hybrid_threshold:
            logger.info(f"Hybrid Path: Intent='{result.intent}' (Conf={result.confidence})")
            return "hybrid"
        else:
            logger.info(f"Full LLM Reasoning: (Conf={result.confidence})")
            return "llm"
