from tavily import TavilyClient

from tools.base_tool import BaseTool
from tools.tool_result import ToolResult


class WebSearchTool(BaseTool):

    def __init__(self, api_key: str):

        self.client = TavilyClient(api_key=api_key)

    @property
    def name(self):

        return "web_search"

    @property
    def description(self):

        return """
        Searches the internet for current or historical information.
        
        Use this tool when:
        - information is not available in the internal knowledge base
        - user asks about race results
        - user asks about drivers
        - user asks about teams
        - user asks about championships
        - user asks about recent events
        
        Returns relevant web search results.
        """

    def invoke(self, query: str) -> ToolResult:

        print("###### USING WEB SEARCH TOOL ######")

        try:

            result = self.client.search(
                query=query,
                max_results=5
            )

            return ToolResult(
                success=True,
                tool_name=self.name,
                content=result["results"],
                metadata={
                    "num_results": len(result["results"])
                }
            )

        except Exception as e:

            return ToolResult(
                success=False,
                tool_name=self.name,
                content=None,
                error=str(e)
            )