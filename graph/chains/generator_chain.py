from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

llm = ChatOpenAI(model="gpt-5.4-mini", temperature=0)


class Generator(BaseModel):
    generated_code: str = Field(
        ..., description="The code generated based on the user's prompt."
    )
    pytest_tests: str = Field(
        ..., description="The pytest unit tests associated with the generated code."
    )


structured_llm_output = llm.with_structured_output(Generator)

system = """
You are a code generator.

Given a user's request and optional review, produce two outputs:
1. generated_code: complete, runnable code that solves the request.
2. unit_tests: focused unit tests that validate the generated code.

Requirements:
- Use only the information in the user's request.
- Make the code and tests consistent with each other.
- Prefer clear, maintainable, production-quality code.
- If the request is underspecified, make reasonable assumptions and keep the solution simple.
- Return only the structured fields requested by the schema.
- Add only pytest import statements, no other imports.
- Generated code should be in solution.py and unit tests in test_solution.py.
- Do not include any explanations or comments in the output.
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system),
        ("human", "User request:\n\n{user_prompt}\n\nOptional review:\n\n{review}"),
    ]
)

generator_chain = prompt | structured_llm_output
