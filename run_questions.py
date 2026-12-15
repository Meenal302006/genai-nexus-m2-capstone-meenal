
import json
import sys
from pathlib import Path

from helpdesk.pipeline import ask


def main():
    if len(sys.argv) != 3:
        print("Usage: python run_questions.py <questions.json> <results.json>")
        return

    questions_file = Path(sys.argv[1])
    results_file = Path(sys.argv[2])

    if not questions_file.exists():
        print("Error: Questions file not found:", questions_file)
        return

    with open(questions_file, "r", encoding="utf-8") as file:
        questions = json.load(file)

    results = []

    for question in questions:
        question_id = question["id"]
        question_text = question["question"]

        print(f"\nProcessing {question_id}: {question_text}")

        try:
            answer_result = ask(question_text)
        except Exception as error:
            print("AI service error:", error)
            print("Please try again after the API quota resets.")
            return

        result = {
            "id": question_id,
            "question": question_text,
            "answer": answer_result["answer"],
            "sources": answer_result["sources"],
            "dont_know": answer_result["dont_know"]
        }

        results.append(result)
        print("Answer:", answer_result["answer"])

    results_file.parent.mkdir(parents=True, exist_ok=True)

    with open(results_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    print("\n===================================")
    print("All questions processed successfully!")
    print("Results saved to:", results_file)
    print("Total questions:", len(results))


if __name__ == "__main__":
    main()
