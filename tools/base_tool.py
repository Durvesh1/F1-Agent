from abc import ABC, abstractmethod

from langchain_core.tools import StructuredTool


class BaseTool(ABC):

    @property
    @abstractmethod
    def name(self):
        pass

    @property
    @abstractmethod
    def description(self):
        pass

    @abstractmethod
    def invoke(self, *args, **kwargs):
        pass

    def to_langchain_tool(self):

        return StructuredTool.from_function(
            func=self.invoke,
            name=self.name,
            description=self.description
        )