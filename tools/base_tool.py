from abc import ABC, abstractmethod

from langchain_core.tools import StructuredTool

from tools.tool_result import ToolResult


class BaseTool(ABC):

    @property
    @abstractmethod
    def name(self)-> str:
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        pass

    @abstractmethod
    def invoke(self, *args, **kwargs) -> ToolResult:
        pass

    def to_langchain_tool(self):

        return StructuredTool.from_function(
            func=self.invoke,
            name=self.name,
            description=self.description
        )