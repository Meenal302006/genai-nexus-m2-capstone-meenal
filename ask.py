
from helpdesk.pipeline import ask


def main():
    print("=" * 55)
    print("     NORTHFIELD INSTITUTE - STUDENT HELP DESK")
    print("=" * 55)
    print("Ask your questions about institute rules and policies.")
    print("Type 'exit' to close the help desk.")

    while True:
        question = input("\nYour question: ").strip()

        if question.lower() == "exit":
            print("\nThank you for using the Student Help Desk!")
            break

        if not question:
            print("Please enter a question.")
            continue

        result = ask(question)

        print("\nHelp Desk Answer:")
        print(result["answer"])

        if result["sources"]:
            print("\nSources:")
            for source in result["sources"]:
                print(
                    f"- {source['doc']}, "
                    f"Page {source['page']}"
                )

        print("\nDon't know:", result["dont_know"])


if __name__ == "__main__":
    main()
