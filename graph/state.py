from typing import TypedDict


class GraphState(TypedDict):
    """
    Represents the state of the graph.

    Attributes:
        user_prompt (str): The user's prompt or input.
        generated_code (str): The code generated based on the user's prompt.
        unit_tests (str): The unit tests associated with the generated code.
        feedback_logs (str): Logs containing feedback on the generated code.
        attempts (int): The number of attempts made to generate code.
    """

    user_prompt: str
    generated_code: str
    unit_tests: str
    feedback_logs: str
    attempts: int = 0
