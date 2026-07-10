from langgraph.graph import START
from langgraph.graph import END
from langgraph.graph import StateGraph

from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition

from agent.node import assistant
from agent.state import AgentState


def build_graph(llm, tools):

    graph_builder = StateGraph(AgentState)

    graph_builder.add_node("assistant", lambda state: assistant(state, llm))

    graph_builder.add_node("tools", ToolNode(tools))

    graph_builder.add_edge(START, "assistant")

    graph_builder.add_conditional_edges(
        "assistant",
        tools_condition,
        {
            "tools": "tools",
            END: END
        }
    )

    graph_builder.add_edge("tools", "assistant")

    return graph_builder.compile()