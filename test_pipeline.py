
from helpdesk.pipeline import ask

question = "Will my condonation request definitely be approved?"

result = ask(question)

print("\nSTUDENT QUESTION:")
print(question)

print("\nHELP DESK ANSWER:")
print(result["answer"])

print("\nSOURCES:")
for source in result["sources"]:
    print("Document:", source["doc"])
    print("Page:", source["page"])

print("\nDON'T KNOW:")
print(result["dont_know"])
