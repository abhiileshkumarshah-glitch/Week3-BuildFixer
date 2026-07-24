import os

def read_build_log():
    try:
        with open("build_log.txt", "r") as file:
            return file.read()
    except FileNotFoundError:
        return "No build log found"


def analyze_error(log):

    print("===== BUILD ERROR =====")
    print(log)

    print("\n===== AI FIXER RESULT =====")
    print("Analyze the failing test and suggest a code fix.")


if __name__ == "__main__":

    log = read_build_log()

    analyze_error(log)