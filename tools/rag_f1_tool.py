from langchain_core.tools import StructuredTool


class RAGF1Tool:

    def __init__(self, retriever_agent, rag_agent):
        self.retriever = retriever_agent
        self.rag = rag_agent

    @property
    def name(self):
        return "f1_knowledge_base"

    @property
    def description(self):
        return (
            "Search the internal Formula 1 knowledge base to answer questions "
            "about F1 regulations, races, teams, drivers, technical rules and "
            "other Formula 1 related topics."
        )

    def invoke(self, query: str, history: list | None = None):

        docs = self.retriever.retrieve(query)

        answer = self.rag.get_response(query, docs, history or [])

        return {
            "answer": answer,
            "documents": docs
        }