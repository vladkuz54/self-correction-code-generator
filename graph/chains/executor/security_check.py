import subprocess


def security_check(file_path) -> tuple[bool, str]:

    result = subprocess.run(
        ["bandit", "-r", file_path, "-f", "txt"], capture_output=True, text=True
    )

    if result.returncode == 0:
        print("✅ No security issues found.")
        return True, result.stdout

    print("❌ Security issues found:\n")
    return False, f"Security issues found:\n{result.stdout}"


if __name__ == "__main__":
    security_issues, message = security_check("temp/solution.py")
    if security_issues:
        print("❌ Security issues found:\n")
        print(message)
    else:
        print("✅ No security issues found.")
