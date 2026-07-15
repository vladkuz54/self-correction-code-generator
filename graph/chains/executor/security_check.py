import subprocess


def security_check(file_path) -> tuple[bool, str]:

    result = subprocess.run(
        ["bandit", "-r", file_path, "-f", "txt"], capture_output=True, text=True
    )

    if result.returncode == 0:
        return True, result.stdout

    return False, f"Security issues found:\n{result.stdout}"
