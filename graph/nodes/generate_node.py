from pathlib import Path
from typing import Any, Dict

from graph.chains.generator_chain import generator_chain
from graph.state import GraphState


def generate(state: GraphState) -> Dict[str, Any]:
    print("---GENERATING CODE---")

    user_prompt = state["user_prompt"]

    generated_output = generator_chain.invoke({"user_prompt": user_prompt})

    folder_path = Path("temp")
    folder_path.mkdir(parents=True, exist_ok=True)

    with open("temp/solution.py", "w") as f:
        f.write(generated_output.generated_code)

    with open("temp/test_solution.py", "w") as f:
        f.write(generated_output.unit_tests)

    return {
        "generated_code": generated_output.generated_code,
        "unit_tests": generated_output.unit_tests,
    }
