from agents_setup import setup_agents
from guardrails.input_guardrails.prompt_injection_guard import PromptInjectionGuard
from guardrails.input_guardrails.query_normaliser import QueryNormalizer
from guardrails.input_guardrails.query_validator import QueryValidator
from tools.factory import build_tools
from tools.rag_f1_tool import RAGF1Tool

# retriever_agent, rag_agent, embedding_model = setup_agents()
retriever_agent = setup_agents()

rag_tool = RAGF1Tool(retriever_agent)

tools = build_tools([
    rag_tool
])

query_validator = QueryValidator()
query_normaliser = QueryNormalizer()
prompt_injection_check = PromptInjectionGuard()

def main():
    query = ""

    query = input("Please enter a query: ")
    try:
        query = query_validator.run(query)
        query = query_normaliser.run(query)
        query = prompt_injection_check.run(query)
    except Exception as error:
        print("Error: ", error)

    top_chunks = retriever_agent.retrieve(query)
    response = rag_agent.get_response(query, top_chunks, history=[])
    return response