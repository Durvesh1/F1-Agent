from langchain_core.tools import StructuredTool

from tools.base_tool import BaseTool
from tools.tool_result import ToolResult


class RAGF1Tool(BaseTool):

    def __init__(self, retriever_agent):
        self.retriever = retriever_agent

    @property
    def name(self):
        return "f1_regulation_knowledge_base"

    @property
    def description(self):
        return (
            "Search the internal Formula 1 knowledge base to answer questions "
            "about F1 regulations and technical rules only."
        )

    def invoke(self, query: str, history: list | None = None):

        print("####### USING F1 RAG KNOWLEDGE BASE #######")

        docs = self.retriever.retrieve(query)

        try:
            return ToolResult(
                success=True,
                tool_name=self.name,
                content=docs,
                metadata={
                    "num_chunks": len(docs)
                }
            )
        except Exception as e:

            return ToolResult(
                success=False,
                tool_name=self.name,
                content=None,
                error=str(e)
            )