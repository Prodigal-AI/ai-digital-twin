import pytest
import os
import shutil
from ai_digital_twin.core.registry.registry import AgentRegistry
from ai_digital_twin.core.guardrails.policy_engine import PolicyEngine
from ai_digital_twin.core.orchestrator.orchestrator import Orchestrator

@pytest.fixture(scope="session")
def test_config_dir(tmp_path_factory):
    """Create a temporary config directory with basic structure."""
    tmp_dir = tmp_path_factory.mktemp("config")
    (tmp_dir / "agents").mkdir()
    (tmp_dir / "tools").mkdir()
    (tmp_dir / "policies").mkdir()
    return str(tmp_dir)

@pytest.fixture
def registry(test_config_dir):
    return AgentRegistry(config_dir=test_config_dir)

@pytest.fixture
def policy_engine(registry):
    return PolicyEngine(registry)

@pytest.fixture
def orchestrator(registry, policy_engine):
    return Orchestrator(registry, policy_engine)

@pytest.mark.asyncio
async def test_orchestrator_initialization(orchestrator):
    assert orchestrator.graph is not None

@pytest.mark.asyncio
async def test_orchestrator_run_mock(orchestrator):
    result = await orchestrator.run("Hello")
    assert "messages" in result
    assert len(result["messages"]) > 0
    assert result["messages"][-1]["content"] == "Tool execution completed successfully."
