
import json
import sys
import re
from pathlib import Path

# Add the project folder to Python's import path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from helpdesk.pipeline import ask


TEST_FILE = Path(__file__).parent / "test_set.json"


def normalize(text):
    text = text.lower()
    text = re.sub(r"(?<=\d),(?=\d)", "", text)
    return " ".join(text.split())


def check_answer(result, test):
    """Check whether the answer contains all required keywords."""

    if test["kind"] == "decline":
        return result["dont_know"] is True

    if result["dont_know"]:
        return False

    answer = normalize(result["answer"])

    for keyword_group in test["must_include"]:
        if not any(
            normalize(keyword) in answer
            for keyword in keyword_group
        ):
            return False

    return True


def main():
    with open(TEST_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    correct = 0
    total = len(questions)

    print("\nCAMPUS STUDENT HELP DESK - EVALUATION")
    print("=" * 50)

    for test in questions:
        print(f"\n{test['id']}: {test['question']}")

        try:
            result = ask(test["question"])
        except Exception as error:
            print("Result: SKIPPED - API unavailable")
            print("Reason:", error)
            continue
        passed = check_answer(result, test)

        if passed:
            correct += 1
            print("Result: PASS")
        else:
            print("Result: FAIL")

        print("Expected:", test["answer"])
        print("Actual:", result["answer"])

    accuracy = (correct / total) * 100 if total else 0

    print("\n" + "=" * 50)
    print(f"Correct: {correct}/{total}")
    print(f"Accuracy: {accuracy:.2f}%")


if __name__ == "__main__":
    main()
