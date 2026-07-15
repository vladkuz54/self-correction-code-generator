import subprocess


def style_check(file_path) -> tuple[bool, str]:
    lint_result = subprocess.run(
        ["ruff", "check", file_path], capture_output=True, text=True
    )

    format_result = subprocess.run(
        ["ruff", "format", "--check", file_path], capture_output=True, text=True
    )

    if lint_result.returncode == 0 and format_result.returncode == 0:
        return True, "Code style is correct."
    elif lint_result.returncode != 0:
        return False, lint_result.stdout
    elif format_result.returncode != 0:
        return False, format_result.stdout
    else:
        return False, lint_result.stdout + "\n" + format_result.stdout
