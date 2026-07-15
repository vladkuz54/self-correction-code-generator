from typing import Any, Dict

from graph.chains.generator_chain import generator_chain
from graph.state import GraphState


def generate(state: GraphState) -> Dict[str, Any]:
    print("---GENERATING CODE---")

    user_prompt = state.get("user_prompt", "")

    if user_prompt == "":
        raise ValueError("User prompt is required for code generation.")

    attempts = state.get("attempts", 0)

    generated_output = generator_chain.invoke(
        {"user_prompt": user_prompt, "review": state.get("review", "")}
    )

    return {
        "generated_code": generated_output.generated_code,
        "pytest_tests": generated_output.pytest_tests,
        "attempts": attempts + 1,
    }
