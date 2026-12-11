
from helpdesk.pdf_reader import read_all_pdfs
from helpdesk.chunker import create_chunks
from helpdesk.retriever import DocumentRetriever

pages = read_all_pdfs()
chunks = create_chunks(pages)

retriever = DocumentRetriever(chunks)

question = "What percentage of attendance is required to be eligible for end semester examinations?"

results = retriever.search(question)

print("Question:", question)

for result in results:
    print("\nDocument:", result["doc"])
    print("Page:", result["page"])
    print("Score:", round(result["score"], 3))
    print("Text:", result["text"][:500])
