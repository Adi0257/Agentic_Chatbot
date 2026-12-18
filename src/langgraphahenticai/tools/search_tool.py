from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import ToolNode

def get_tools():
    """
    Provides the details about the tools available for the LLM
    """

    tools = [TavilySearchResults(max_result = 2)]
    return tools


def create_tools_node(tools):
    """
    creates the toolnode for the graph of the chatbot
    """
    return ToolNode(tools=tools)