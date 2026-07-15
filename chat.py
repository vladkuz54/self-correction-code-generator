import difflib

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from graph.consts import EXECUTE, GENERATE, REVIEW
from graph.graph import app as workflow_app

DIFF_CSS = """
<style>
table.diff {
    font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
    font-size: 0.8rem;
    border-collapse: collapse;
    width: 100%;
}
table.diff td, table.diff th {
    padding: 2px 6px;
    vertical-align: top;
    white-space: pre-wrap;
    word-break: break-word;
}
table.diff th { background-color: rgba(127, 127, 127, 0.2); }
.diff_header { background-color: rgba(127, 127, 127, 0.15); text-align: right; user-select: none; }
.diff_next { background-color: rgba(127, 127, 127, 0.08); }
.diff_add { background-color: rgba(46, 160, 67, 0.35); }
.diff_chg { background-color: rgba(210, 153, 34, 0.35); }
.diff_sub { background-color: rgba(248, 81, 73, 0.35); }
</style>
"""


def render_diff(old_code: str, new_code: str) -> str:
    differ = difflib.HtmlDiff(wrapcolumn=60)
    table = differ.make_table(
        old_code.splitlines(),
        new_code.splitlines(),
        fromdesc="Broken",
        todesc="Fixed",
    )
    return f'<div style="overflow-x:auto">{table}</div>'


def run_correction(user_prompt: str):
    """Streams the self-correction graph, yielding a message dict per step."""
    prev_code = None
    attempt = 0

    for chunk in workflow_app.stream(
        {"user_prompt": user_prompt}, stream_mode="updates"
    ):
        for node_name, output in chunk.items():
            if node_name == GENERATE:
                attempt += 1
                new_code = output.get("generated_code", "")
                if prev_code is None:
                    yield {"kind": "attempt", "attempt": attempt, "code": new_code}
                else:
                    yield {
                        "kind": "diff",
                        "attempt": attempt,
                        "old_code": prev_code,
                        "new_code": new_code,
                    }
                prev_code = new_code

            elif node_name == EXECUTE:
                passed, _ = output.get("feedback_logs", (False, ""))
                yield {"kind": "status", "passed": passed}

            elif node_name == REVIEW:
                yield {"kind": "review", "text": output.get("review", "")}


def render_message(msg: dict) -> None:
    kind = msg["kind"]

    if kind == "prompt":
        with st.chat_message("user"):
            st.markdown(msg["content"])

    elif kind == "attempt":
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(f"**Attempt {msg['attempt']}**")
            st.code(msg["code"], language="python")

    elif kind == "diff":
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(f"**Attempt {msg['attempt'] - 1} → Attempt {msg['attempt']}**")
            st.markdown(
                render_diff(msg["old_code"], msg["new_code"]), unsafe_allow_html=True
            )

    elif kind == "status":
        with st.chat_message("assistant", avatar="🤖"):
            if msg["passed"]:
                st.success("Tests passed.")
            else:
                st.error("Tests failed.")

    elif kind == "review":
        with st.chat_message("reviewer", avatar="🧐"):
            st.markdown(msg["text"])

    elif kind == "error":
        with st.chat_message("assistant", avatar="🤖"):
            st.error(msg["content"])


st.set_page_config(
    page_title="Self-Correcting Code Generator", page_icon="🛠️", layout="wide"
)
st.title("🛠️ Self-Correcting Code Generator")
st.caption(
    "Describe the code you want. Each self-correction attempt is shown below, "
    "with a side-by-side diff between broken and fixed code."
)
st.markdown(DIFF_CSS, unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    render_message(message)

prompt = st.chat_input("Describe the code you want generated...")
if prompt:
    prompt_message = {"kind": "prompt", "content": prompt}
    st.session_state.messages.append(prompt_message)
    render_message(prompt_message)

    try:
        for step_message in run_correction(prompt):
            st.session_state.messages.append(step_message)
            render_message(step_message)
    except Exception as exc:  # noqa: BLE001
        error_message = {"kind": "error", "content": f"Something went wrong: {exc}"}
        st.session_state.messages.append(error_message)
        render_message(error_message)
