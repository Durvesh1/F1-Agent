from typing import List

from langchain_core.tools import BaseTool


def build_tools(tools) -> List[BaseTool]:

    return [tool.to_langchain_tool() for tool in tools]