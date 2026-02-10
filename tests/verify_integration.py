import asyncio
from ai_digital_twin.core.registry.registry import AgentRegistry
from ai_digital_twin.core.guardrails.policy_engine import PolicyEngine
from ai_digital_twin.services.nlu.local_nlu import LocalNLU
from ai_digital_twin.services.nlu.escalation import EscalationEngine
from ai_digital_twin.services.voice.formatter import VoiceResponseFormatter
from ai_digital_twin.core.audit.audit_logger import AuditLogger
from ai_digital_twin.core.guardrails.guardrails import GuardrailService

async def verify_system():
    print("--- Starting AI Digital Twin Framework Verification ---")
    
    # 1. Initialize Registry
    registry = AgentRegistry(config_dir="config")
    print(f"Loaded agents: {registry.list_agents()}")
    
    # 2. Local NLU & Escalation
    local_nlu = LocalNLU()
    escalation = EscalationEngine(local_nlu)
    
    test_inputs = [
        "Yes, please proceed",
        "Explain the quantum physics of black holes",
        "Stop everything"
    ]
    
    for text in test_inputs:
        route = escalation.get_route(text)
        print(f"Input: '{text}' -> Route: {route}")

    # 3. Voice Formatter
    raw_text = "Here is the data: https://example.com/data. | ID | Value | |----|-------| | 1 | 100 |"
    voice_safe = VoiceResponseFormatter.format_for_voice(raw_text)
    print(f"Voice Formatted: '{voice_safe}'")

    # 4. Audit Logging
    audit = AuditLogger()
    audit.log_interaction(
        session_id="test-session-123",
        agent_name="supervisor",
        user_input="Hello test@example.com",
        agent_output="Hi there! I've redacted your email."
    )
    print("Audit log entry created (with redaction).")

    print("--- Verification Complete ---")

if __name__ == "__main__":
    asyncio.run(verify_system())
