from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

from langgraph.graph import END, StateGraph

from graph.consts import GENERATE
from graph.nodes import generate
from graph.state import GraphState

MAX_ATTEMPTS = 3

workflow = StateGraph(GraphState)

workflow.add_node(GENERATE, generate)
workflow.set_entry_point(GENERATE)

workflow.add_edge(GENERATE, END)

app = workflow.compile()

app.get_graph().draw_mermaid_png(output_file_path="graph.png")
