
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

        try:
           result = ask(question)

        except Exception as error:
           print("\nThe AI service is temporarily unavailable.")
           print("Please try again after some time.")
           print("Error:", error)
           continue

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
