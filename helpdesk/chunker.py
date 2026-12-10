
def create_chunks(pages, max_chars=1000):
    """
    Divide PDF pages into smaller meaningful chunks.
    Keep document name and page number.
    """

    all_chunks = []

    for page in pages:

        text = page["text"]

        # Separate text into paragraphs
        paragraphs = text.split("\n\n")

        current_text = ""

        for paragraph in paragraphs:

            paragraph = paragraph.strip()

            if not paragraph:
                continue

            # Add paragraph if it fits
            if len(current_text) + len(paragraph) <= max_chars:

                current_text += paragraph + "\n\n"

            else:
                # Save the previous chunk
                if current_text:
                    all_chunks.append({
                        "doc": page["doc"],
                        "page": page["page"],
                        "text": current_text.strip()
                    })

                # Start a new chunk
                current_text = paragraph + "\n\n"

        # Save the remaining text
        if current_text:
            all_chunks.append({
                "doc": page["doc"],
                "page": page["page"],
                "text": current_text.strip()
            })

    return all_chunks
