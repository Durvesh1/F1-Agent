from agent.graph import build_graph
from agents_setup import setup_agents
from guardrails.input_guardrails.prompt_injection_guard import PromptInjectionGuard
from guardrails.input_guardrails.query_normaliser import QueryNormalizer
from guardrails.input_guardrails.query_validator import QueryValidator
from llm_services.llm_ollama_service import LLM_Ollama_Service
from tools.factory import build_tools
from tools.rag_f1_tool import RAGF1Tool
from langchain_core.messages import HumanMessage


retriever_agent = setup_agents()

rag_tool = RAGF1Tool(retriever_agent)

tools = build_tools([
    rag_tool
])


llm_service = LLM_Ollama_Service(model="qwen3.5:9b", temperature=0)

llm = llm_service.get_llm().bind_tools(tools)

graph = build_graph(llm, tools)


from langchain_core.messages import HumanMessage

messages = []

while True:

    query = input("You: ")

    if query.lower() in {"exit", "quit"}:
        break

    messages.append(HumanMessage(content=query))

    response = graph.invoke({
        "messages": messages
    })

    messages = response["messages"]

    print(f"\nAgent: {messages[-1].content}\n")



# query_validator = QueryValidator()
# query_normaliser = QueryNormalizer()
# prompt_injection_check = PromptInjectionGuard()
#
# def main():
#     query = ""
#
#     query = input("Please enter a query: ")
#     try:
#         query = query_validator.run(query)
#         query = query_normaliser.run(query)
#         query = prompt_injection_check.run(query)
#     except Exception as error:
#         print("Error: ", error)
#
#     top_chunks = retriever_agent.retrieve(query)
#     response = rag_agent.get_response(query, top_chunks, history=[])
#     return response