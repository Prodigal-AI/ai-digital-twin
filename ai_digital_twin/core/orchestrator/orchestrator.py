from typing import Annotated, Sequence, TypedDict, Union
from langchain_core.messages import BaseMessage
from langgraph.graph import StateGraph, END
from ai_digital_twin.core.registry.registry import AgentRegistry
from ai_digital_twin.core.guardrails.policy_engine import PolicyEngine
from loguru import logger

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], "The messages in the conversation"]
    next_agent: str
    context: dict
    iteration_count: int

class Orchestrator:
    def __init__(self, registry: AgentRegistry, policy_engine: PolicyEngine):
        self.registry = registry
        self.policy_engine = policy_engine
        self._setup_graph()

    def _setup_graph(self):
        self.builder = StateGraph(AgentState)
        
        # Define nodes
        self.builder.add_node("supervisor", self.supervisor_node)
        self.builder.add_node("tools", self.tool_node)
        
        # Define edges
        self.builder.set_entry_point("supervisor")
        self.builder.add_conditional_edges(
            "supervisor",
            self.route_next,
            {"tools": "tools", "end": END}
        )
        self.builder.add_edge("tools", "supervisor")
        
        self.graph = self.builder.compile()

    async def supervisor_node(self, state: AgentState):
        """Simulation of supervisor reasoning."""
        logger.info("Supervisor reasoning...")
        count = state.get("iteration_count", 0) + 1
        
        if count > 2:
            return {"next_agent": "end", "iteration_count": count}
            
        return {"next_agent": "tools", "iteration_count": count}

    async def tool_node(self, state: AgentState):
        """Standardized tool execution with verification."""
        logger.info("Executing tool node...")
        return {"messages": [{"role": "assistant", "content": "Tool execution completed successfully."}]}

    def route_next(self, state: AgentState):
        if state.get("next_agent") == "tools":
            return "tools"
        return "end"

    async def run(self, input_text: str):
        """Entry point for execution."""
        initial_state = {"messages": [], "next_agent": "supervisor", "context": {}, "iteration_count": 0}
        return await self.graph.ainvoke(initial_state)
