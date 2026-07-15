from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

llm = ChatOpenAI(model="gpt-5.4-mini", temperature=0)


class Generator(BaseModel):
    generated_code: str = Field(
        ..., description="The code generated based on the user's prompt."
    )
    unit_tests: str = Field(
        ..., description="The unit tests associated with the generated code."
    )


structured_llm_output = llm.with_structured_output(Generator)

system = """
You are a code generator.

Given a user's request, produce two outputs:
1. generated_code: complete, runnable code that solves the request.
2. unit_tests: focused unit tests that validate the generated code.

Requirements:
- Use only the information in the user's request.
- Make the code and tests consistent with each other.
- Prefer clear, maintainable, production-quality code.
- If the request is underspecified, make reasonable assumptions and keep the solution simple.
- Return only the structured fields requested by the schema.
- Name of the generated code file should be 'solution.py'.
- Name of the unit tests file should be 'test_solution.py'.
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system),
        ("human", "User request:\n\n{user_prompt}"),
    ]
)

generator_chain = prompt | structured_llm_output
