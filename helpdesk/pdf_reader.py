
from pathlib import Path
import pymupdf


# Find the documents folder
BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENTS_DIR = (
    BASE_DIR / "data" / "campus_capstone_pack" / "documents"
)


def read_pdf(file_path):
    """Read a PDF and extract text page by page."""

    document = pymupdf.open(file_path)

    pages = []

    for page_number, page in enumerate(document, start=1):

        text = page.get_text("text")

        pages.append({
            "doc": Path(file_path).name,
            "page": page_number,
            "text": text
        })

    document.close()

    return pages


def read_all_pdfs():

    all_pages = []

    for pdf_file in DOCUMENTS_DIR.glob("*.pdf"):

        pages = read_pdf(pdf_file)

        all_pages.extend(pages)

    return all_pages


if __name__ == "__main__":

    pages = read_all_pdfs()

    print("Total pages extracted:", len(pages))

    for page in pages:
        print("\nDocument:", page["doc"])
        print("Page:", page["page"])
        print("Text:", page["text"][:200])
