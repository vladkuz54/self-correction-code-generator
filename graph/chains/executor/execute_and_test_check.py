import os
import subprocess
import tempfile

from graph.chains.executor.security_check import security_check
from graph.chains.executor.style_check import style_check
from graph.chains.executor.syntax_check import syntax_check


def execute_and_test_check(code: str, tests: str) -> tuple[bool, str]:
    with tempfile.TemporaryDirectory() as temp_dir:
        code_path = os.path.join(temp_dir, "solution.py")
        test_path = os.path.join(temp_dir, "test_solution.py")

        with open(code_path, "w") as code_file:
            code_file.write(code)

        with open(test_path, "w") as test_file:
            test_file.write(tests)

        style = style_check(code_path)
        if not style[0]:
            return style

        syntax = syntax_check(code)
        if not syntax[0]:
            return syntax

        security = security_check(code_path)
        if not security[0]:
            return security

        try:
            result = subprocess.run(
                ["pytest", test_path], capture_output=True, text=True, timeout=10
            )

            if result.returncode == 0:
                return True, "All tests passed."
            else:
                return False, f"Tests failed:\n{result.stdout}\n{result.stderr}"
        except subprocess.TimeoutExpired:
            return False, "Test execution timed out."
