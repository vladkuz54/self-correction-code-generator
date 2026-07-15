from typing import TypedDict


class GraphState(TypedDict):
    """
    Represents the state of the graph.

    Attributes:
        user_prompt (str): The user's prompt or input.
        generated_code (str): The code generated based on the user's prompt.
        pytest_tests (str): The pytest unit tests associated with the generated code.
        feedback_logs (tuple[bool, str]): Logs containing feedback on the generated code.
        attempts (int): The number of attempts made to generate code.
        review (str): A review or summary of the generated code and tests.
    """

    user_prompt: str
    generated_code: str
    pytest_tests: str
    feedback_logs: tuple[bool, str] = (True, "Initial state: No feedback yet.")
    attempts: int = 0
    review: str
