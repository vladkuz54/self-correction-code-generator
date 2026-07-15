from pathlib import Path
from typing import Any, Dict

from graph.chains.review_chain import review_chain
from graph.state import GraphState


def review(state: GraphState) -> Dict[str, Any]:
    print("---REVIEWING CODE---")

    user_prompt = state.get("user_prompt", "")
    generated_code = state.get("generated_code", "")
    pytest_tests = state.get("pytest_tests", "")
    feedback_logs = state.get("feedback_logs", [None, None])[1]

    review_output = review_chain.invoke(
        {
            "user_prompt": user_prompt,
            "generated_code": generated_code,
            "pytest_tests": pytest_tests,
            "feedback_logs": feedback_logs,
        }
    )

    return {
        "feedback_logs": (True, "Review completed successfully."),
        "review": review_output.review,
    }
