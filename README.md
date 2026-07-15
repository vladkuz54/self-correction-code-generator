# Self-Correcting Code Generator

This project is a small LangGraph-based code generation app. You describe the code you want, the workflow generates a solution and pytest tests, then runs style, syntax, security, and test checks. If the checks fail, the graph can review the result and try again.

There are two entry points:

- `chat.py` launches the Streamlit UI.
- `main.py` runs a simple scripted example from the terminal.

## Requirements

- Python 3.13.13
- `uv`
- An OpenAI API key in `.env`

## Install With uv

1. Install `uv` if you do not already have it.
2. Clone the repository and open the project folder.
3. Create your environment and install dependencies:

```powershell
uv sync
```

If you want `uv` to manage the Python version explicitly, install it first:

```powershell
uv python install 3.13.13
uv sync --python 3.13.13
```

4. Create a `.env` file in the project root and add your OpenAI key:

```env
OPENAI_API_KEY=your_key_here
```

## Run The App

Start the Streamlit interface:

```powershell
uv run streamlit run chat.py
```

Run the scripted example:

```powershell
uv run python main.py
```

## How It Works

The workflow is built around a generate-review-execute loop:

1. Generate Python code and matching pytest tests from the user prompt.
2. Run the generated code through formatting, linting, syntax, and security checks.
3. Execute the generated tests.
4. If checks fail, review the output and feed that feedback back into the next attempt.

The Streamlit UI shows each attempt and displays a diff between the broken and corrected code.
