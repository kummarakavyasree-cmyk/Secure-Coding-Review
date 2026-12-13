
import ast
import re

def review_code(code):
    issues = []

    checks = [
        {
            "pattern": r"\beval\s*\(",
            "issue": "Use of eval()",
            "suggestion": "Avoid eval(). Use safer alternatives such as ast.literal_eval() for literal data."
        },
        {
            "pattern": r"\bexec\s*\(",
            "issue": "Use of exec()",
            "suggestion": "Avoid executing dynamically supplied code."
        },
        {
            "pattern": r"\bpassword\s*=\s*['\"]",
            "issue": "Hardcoded password",
            "suggestion": "Do not store passwords directly in source code. Use secure configuration."
        },
        {
            "pattern": r"\binput\s*\(.*\).*(?:execute|query)",
            "issue": "Possible unsafe user input handling",
            "suggestion": "Validate input and use parameterized database queries."
        },
        {
            "pattern": r"\bdebug\s*=\s*True",
            "issue": "Debug mode enabled",
            "suggestion": "Disable debug mode in production."
        }
    ]

    for check in checks:
        if re.search(check["pattern"], code, re.IGNORECASE):
            issues.append((check["issue"], check["suggestion"]))

    try:
        ast.parse(code)
    except SyntaxError as error:
        issues.append((
            "Syntax error",
            f"Check the Python syntax near line {error.lineno}."
        ))

    return issues


def main():
    print("=" * 45)
    print("       SECURE CODING REVIEW TOOL")
    print("=" * 45)

    filename = input("Enter Python file name to review: ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            code = file.read()

        print("\nReviewing file:", filename)
        print("-" * 45)

        issues = review_code(code)

        if issues:
            print("Potential security issues found:\n")

            for number, (issue, suggestion) in enumerate(issues, 1):
                print(f"{number}. Issue: {issue}")
                print("   Recommendation:", suggestion)
                print()

            print("Total issues found:", len(issues))
        else:
            print("No issues detected by the basic checks.")

        print("\nReview completed.")

    except FileNotFoundError:
        print("Error: File not found. Check the file name.")
    except OSError as error:
        print("Unable to read file:", error)


if __name__ == "__main__":
    main()