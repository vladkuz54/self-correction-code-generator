from dotenv import load_dotenv

load_dotenv()

from graph.graph import app

if __name__ == "__main__":
    print(
        app.invoke(
            input={
                "user_prompt": "Write a Python function that takes a list of integers and returns the sum of the even numbers in the list."
            }
        )
    )
