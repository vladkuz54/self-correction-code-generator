from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

llm = ChatOpenAI(model="gpt-5.4-mini", temperature=0)


class Review(BaseModel):
    review: str = Field(
        ..., description="A review or summary of the generated code and tests."
    )


structured_llm_output = llm.with_structured_output(Review)

system = """
You are a code reviewer.

Given a check results and the generated code, produce a review that includes:
- Problems found in the code or tests.
- Suggestions for improvement.

Requirements:
- Use only the information in the check results and generated code.
- Make the review clear, concise, and actionable.
- Return only the structured fields requested by the schema.
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system),
        (
            "human",
            "User request:\n\n{user_prompt}\n\nGenerated code:\n\n{generated_code}\n\nUnit tests:\n\n{pytest_tests}\n\nCheck results:\n\n{feedback_logs}",
        ),
    ]
)

review_chain = prompt | structured_llm_output
