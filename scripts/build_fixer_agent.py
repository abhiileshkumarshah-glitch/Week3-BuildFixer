import os


def read_build_log():

    try:
        with open("build_log.txt", "r") as file:
            return file.read()

    except FileNotFoundError:
        return """
FAILED tests/test_calculator.py::test_add

Expected: 5
Received: -1

Bug found in calculator.py
"""


def ai_build_fixer(error):

    print("===== BUILD FIXER AGENT =====")

    print("\nAnalyzing build error...\n")

    print(error)

    print("\n===== FIX GENERATED =====")

    print("""
File:
src/calculator.py

Problem:
The add function is subtracting numbers.

Current code:

return a - b


Recommended fix:

return a + b

The test should pass after this change.
""")


if __name__ == "__main__":

    log = read_build_log()

    ai_build_fixer(log)