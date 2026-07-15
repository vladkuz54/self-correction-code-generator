from dotenv import load_dotenv

load_dotenv()

from langgraph.graph import END, StateGraph

from graph.consts import EXECUTE, GENERATE, REVIEW
from graph.nodes import execute, generate, review
from graph.state import GraphState

MAX_ATTEMPTS = 3


def decide_to_make_review(state: GraphState) -> bool:
    """
    Decide whether to make a review based on the current state.
    Returns True if a review is needed, False otherwise.
    """
    feedback_logs = state.get(
        "feedback_logs", (True, "Initial state: No feedback yet.")
    )
    attempts = state.get("attempts", 0)

    if not feedback_logs[0] and attempts <= MAX_ATTEMPTS:
        return REVIEW
    return END


workflow = StateGraph(GraphState)

workflow.add_node(GENERATE, generate)
workflow.add_node(EXECUTE, execute)
workflow.add_node(REVIEW, review)
workflow.set_entry_point(GENERATE)

workflow.add_edge(GENERATE, EXECUTE)
workflow.add_conditional_edges(
    EXECUTE, decide_to_make_review, path_map={REVIEW: REVIEW, END: END}
)

workflow.add_edge(REVIEW, GENERATE)

app = workflow.compile()

app.get_graph().draw_mermaid_png(output_file_path="graph.png")
