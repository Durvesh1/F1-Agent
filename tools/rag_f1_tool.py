from tools.base_tool import BaseTool


class RAGTool(BaseTool):

    def __init__(self,retriever_agent,rag_agent):

        self.retriever = retriever_agent
        self.rag = rag_agent

    @property
    def name(self):
        return "rag"

    @property
    def description(self):
        return "Searches the internal F1 knowledge base and answers questions using retrieved documents."

    def execute(self,query: str,history: list | None = None):

        docs = self.retriever.retrieve(query)

        answer = self.rag.get_response(query,docs,history or [])

        return {
            "answer": answer,
            "documents": docs
        }