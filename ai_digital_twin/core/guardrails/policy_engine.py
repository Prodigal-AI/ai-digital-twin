from ai_digital_twin.models.agent import AgentConfig, ToolConfig, PolicyConfig
from ai_digital_twin.core.registry.registry import AgentRegistry
from loguru import logger

class PolicyEngine:
    def __init__(self, registry: AgentRegistry):
        self.registry = registry

    def check_tool_permission(self, agent_name: str, tool_name: str) -> bool:
        """
        Checks if an agent has permission to use a specific tool based on its policies.
        """
        agent = self.registry.get_agent(agent_name)
        if not agent:
            logger.error(f"Agent {agent_name} not found in registry")
            return False

        # If tool is explicitly in agent's tool list, allow it for now
        # In a real enterprise system, we would check policy rules
        if tool_name in agent.tools:
            return True

        # Check policies
        for policy_name in agent.policies:
            policy = self.registry.policies.get(policy_name)
            if policy:
                # Simple logic: if policy has a rule allowing the tool, return True
                for rule in policy.rules:
                    if rule.get("action") == "allow_tool" and rule.get("tool") == tool_name:
                        return True
                    if rule.get("action") == "allow_all_tools":
                        return True

        logger.warning(f"Agent {agent_name} denied access to tool {tool_name}")
        return False

    def validate_output(self, agent_name: str, output: str) -> str:
        """
        Validates agent output against policies (e.g., PII masking).
        """
        # Placeholder for output guardrails
        return output
