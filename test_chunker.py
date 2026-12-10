
from helpdesk.pdf_reader import read_all_pdfs
from helpdesk.chunker import create_chunks


# Read all PDF pages
pages = read_all_pdfs()

# Divide pages into chunks
chunks = create_chunks(pages)

print("Total PDF pages:", len(pages))
print("Total chunks created:", len(chunks))

# Display first three chunks
for number, chunk in enumerate(chunks[:3], start=1):

    print("\nChunk:", number)
    print("Document:", chunk["doc"])
    print("Page:", chunk["page"])
    print("Text:", chunk["text"][:300])
