import subprocess


def style_check(file_path) -> tuple[bool, str]:
    lint_result = subprocess.run(
        ["ruff", "check", file_path], capture_output=True, text=True
    )

    format_result = subprocess.run(
        ["ruff", "format", file_path], capture_output=True, text=True
    )

    if lint_result.returncode == 0 and format_result.returncode == 0:
        print("✅ Code style is correct.")
        return True, "Code style is correct."
    elif lint_result.returncode != 0:
        print("❌ Code style issues found:\n")
        print(lint_result.stdout)
        return False, lint_result.stdout
    elif format_result.returncode != 0:
        print("❌ Code formatting issues found:\n")
        print(format_result.stdout)
        return False, format_result.stdout
    else:
        print("❌ Code style and formatting issues found:\n")
        print(lint_result.stdout)
        print(format_result.stdout)
        return False, lint_result.stdout + "\n" + format_result.stdout
