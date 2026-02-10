import yaml
import os
from typing import Dict, List, Optional
from ai_digital_twin.models.agent import AgentConfig, ToolConfig, PolicyConfig
from loguru import logger

class AgentRegistry:
    def __init__(self, config_dir: str):
        self.config_dir = config_dir
        self.agents: Dict[str, AgentConfig] = {}
        self.tools: Dict[str, ToolConfig] = {}
        self.policies: Dict[str, PolicyConfig] = {}
        self.load_configurations()

    def load_configurations(self):
        """
        Loads all agent, tool, and policy configurations from the config directory.
        """
        logger.info(f"Loading configurations from {self.config_dir}")
        self._load_type("agents", AgentConfig, self.agents)
        self._load_type("tools", ToolConfig, self.tools)
        self._load_type("policies", PolicyConfig, self.policies)

    def _load_type(self, sub_dir: str, model_class, target_dict):
        path = os.path.join(self.config_dir, sub_dir)
        if not os.path.exists(path):
            logger.warning(f"Directory {path} does not exist. Skipping.")
            return

        for filename in os.listdir(path):
            if filename.endswith(".yaml") or filename.endswith(".yml"):
                file_path = os.path.join(path, filename)
                try:
                    with open(file_path, "r") as f:
                        config_data = yaml.safe_load(f)
                        if config_data:
                            config_obj = model_class(**config_data)
                            target_dict[config_obj.name] = config_obj
                            logger.info(f"Loaded {sub_dir[:-1]} configuration: {config_obj.name}")
                except Exception as e:
                    logger.error(f"Failed to load {file_path}: {e}")

    def get_agent(self, name: str) -> Optional[AgentConfig]:
        return self.agents.get(name)

    def get_tool(self, name: str) -> Optional[ToolConfig]:
        return self.tools.get(name)

    def list_agents(self) -> List[str]:
        return list(self.agents.keys())
