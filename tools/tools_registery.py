from typing import Dict, List

from tools.base_tool import BaseTool


class ToolRegistry:

    def __init__(self):
        self._tools: Dict[str, BaseTool] = {}

    def register(self, tool: BaseTool) -> None:
        self._tools[tool.name] = tool

    def get_tool(self, name: str) -> BaseTool:
        if name not in self._tools:
            raise ValueError(f"Tool '{name}' is not registered.")

        return self._tools[name]

    def list_tools(self) -> List[BaseTool]:
        return list(self._tools.values())

    def has_tool(self, name: str) -> bool:
        return name in self._tools