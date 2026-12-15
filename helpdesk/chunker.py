
import re


def create_chunks(pages, max_chars=1000):
    """
    Split PDF pages into manageable text chunks.

    Preserve document names, page numbers, clause text,
    and nearby table rows.
    """

    all_chunks = []

    for page in pages:
        text = page["text"]

        # Normalize line endings and remove empty lines.
        lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip()
        ]

        current_lines = []
        current_length = 0

        for line in lines:

            # Keep normal lines together.
            if len(line) <= max_chars:

                extra_length = len(line) + (
                    1 if current_lines else 0
                )

                if (
                    current_length + extra_length > max_chars
                    and current_lines
                ):
                    all_chunks.append({
                        "doc": page["doc"],
                        "page": page["page"],
                        "text": "\n".join(current_lines)
                    })

                    current_lines = []
                    current_length = 0

                current_lines.append(line)
                current_length += len(line) + 1

            else:
                # Save the previous chunk first.
                if current_lines:
                    all_chunks.append({
                        "doc": page["doc"],
                        "page": page["page"],
                        "text": "\n".join(current_lines)
                    })

                    current_lines = []
                    current_length = 0

                # Split unusually long lines at sentence or word boundaries.
                parts = re.split(r"(?<=[.!?;])\s+", line)

                for part in parts:
                    part = part.strip()

                    while len(part) > max_chars:
                        split_at = part.rfind(" ", 0, max_chars)

                        if split_at == -1:
                            split_at = max_chars

                        all_chunks.append({
                            "doc": page["doc"],
                            "page": page["page"],
                            "text": part[:split_at].strip()
                        })

                        part = part[split_at:].strip()

                    if part:
                        current_lines.append(part)
                        current_length = len(part)

        # Save the remaining text.
        if current_lines:
            all_chunks.append({
                "doc": page["doc"],
                "page": page["page"],
                "text": "\n".join(current_lines)
            })

    return all_chunks
