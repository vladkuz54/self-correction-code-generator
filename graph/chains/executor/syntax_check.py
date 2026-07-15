import ast


def syntax_check(code: str) -> tuple[bool, str]:
    try:
        ast.parse(code)
        print("✅ Syntax is valid.")
        return True, "Syntax is valid."
    except SyntaxError as e:
        print(f"❌ SyntaxError on line {e.lineno}: {e.msg}")
        return False, f"SyntaxError on line {e.lineno}: {e.msg}\nCode snippet: {e.text}"
