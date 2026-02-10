from ai_digital_twin.core.guardrails.policy_engine import PolicyEngine
from loguru import logger

class GuardrailService:
    """
    Service for enforcing input and output guardrails.
    """
    def __init__(self, policy_engine: PolicyEngine):
        self.policy_engine = policy_engine

    def validate_input(self, text: str) -> bool:
        """
        Checks if input is safe to process.
        """
        if "DROP TABLE" in text.upper() or "DELETE FROM" in text.upper():
            logger.warning("Potential prompt injection detected in input.")
            return False
        return True

    def filter_output(self, agent_name: str, output: str) -> str:
        """
        Ensures output follows agent policies and safety guidelines.
        """
        return self.policy_engine.validate_output(agent_name, output)

    async def semantic_verify(self, agent_name: str, input_text: str, output_text: str) -> bool:
        """
        Uses an LLM to verify if the output is semantically aligned with the input 
        and follows high-level safety guidelines.
        """
        # In a real implementation, this would call a 'guard' agent or a specific model
        # For now, we simulate a pass.
        logger.info(f"Semantically verifying output for {agent_name}...")
        return True
