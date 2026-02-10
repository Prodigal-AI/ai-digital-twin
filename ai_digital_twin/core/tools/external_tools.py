from typing import List, Any, Callable
from langchain.tools import BaseTool
from langchain_community.tools.tavily_search import TavilySearchResults
from loguru import logger

class ExternalToolLoader:
    """
    Standardized loader for external toolkits (Tavily, Google, etc.)
    Acts as a bridge between LangChain community tools and the framework's ToolRegistry.
    """
    
    @staticmethod
    def get_tavily_search(api_key: str = None) -> BaseTool:
        """Returns a Tavily search tool."""
        if api_key:
            import os
            os.environ["TAVILY_API_KEY"] = api_key
        return TavilySearchResults()

    @staticmethod
    def wrap_langchain_tool(tool: BaseTool) -> Callable:
        """Wraps a LangChain tool into a standard framework-compatible callable."""
        def wrapped(*args, **kwargs):
            try:
                return tool.run(*args, **kwargs)
            except Exception as e:
                logger.error(f"Tool execution failed: {tool.name}. Error: {str(e)}")
                raise e
        
        wrapped.__name__ = tool.name
        wrapped.__doc__ = tool.description
        return wrapped
