from langgraph.graph import START, END, StateGraph
from langgraph.checkpoint.memory import InMemorySaver
from app_graph.nodes import NODE_ROUTER, NODE_COLLECT_HISTORICAL_BATCH_DATA, NODE_AGGREGATOR
from app_graph.graph_state import WFGraphState

in_mem_checkpointer = InMemorySaver()

graph_parallel_builder = StateGraph(WFGraphState)

graph_parallel_builder.add_node("NODE_ROUTER", NODE_ROUTER);
graph_parallel_builder.add_node("NODE_COLLECT_HISTORICAL_BATCH_DATA", NODE_COLLECT_HISTORICAL_BATCH_DATA);
graph_parallel_builder.add_node("NODE_AGGREGATOR", NODE_AGGREGATOR);

graph_parallel_builder.add_edge(START, "NODE_ROUTER")
graph_parallel_builder.add_edge("NODE_ROUTER", "NODE_COLLECT_HISTORICAL_BATCH_DATA")

graph_parallel_builder.add_edge("NODE_COLLECT_HISTORICAL_BATCH_DATA", "NODE_AGGREGATOR")

graph_parallel_builder.add_edge("NODE_AGGREGATOR", END)

GRAPH_PARALLEL = graph_parallel_builder.compile(checkpointer=in_mem_checkpointer)














