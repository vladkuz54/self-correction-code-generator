from typing import Any, Dict

from graph.chains.executor.execute_and_test_check import execute_and_test_check
from graph.state import GraphState


def execute(state: GraphState) -> Dict[str, Any]:
    print("---EXECUTING CODE---")

    code = state.get("generated_code", "")
    if code == "":
        raise ValueError("Generated code is required for execution.")

    tests = state.get("pytest_tests", "")
    if tests == "":
        raise ValueError("Pytest tests are required for execution.")

    feedback_logs = execute_and_test_check(code, tests)

    return {"feedback_logs": feedback_logs}
