
import json
import os

from dotenv import load_dotenv
from google import genai

from helpdesk.pdf_reader import read_all_pdfs
from helpdesk.chunker import create_chunks
from helpdesk.retriever import DocumentRetriever


load_dotenv()

MODEL_NAME = "gemini-3.5-flash"

# Prepare the documents and search system
pages = read_all_pdfs()
chunks = create_chunks(pages)
retriever = DocumentRetriever(chunks)


def ask(question):
    """
    Answer a student question using only the institute documents.
    """

    question = question.strip()

    if not question:
        return {
            "answer": "I don't know",
            "sources": [],
            "dont_know": True
        }

    # Find relevant document chunks
    results = retriever.search(question, top_k=3)

    if not results:
        return {
            "answer": "I don't know",
            "sources": [],
            "dont_know": True
        }

    # Read the Gemini API key
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing. Check your .env file."
        )

    client = genai.Client(api_key=api_key)

    # Prepare document context for Gemini
    context = ""

    for index, result in enumerate(results):
        context += (
            f"\nDOCUMENT {index}\n"
            f"Document name: {result['doc']}\n"
            f"PDF page: {result['page']}\n"
            f"Text:\n{result['text']}\n"
        )

    prompt = f"""
You are the Campus Student Help Desk of Northfield Institute
of Technology.

Answer the student's question using ONLY the document
information provided below.

Rules:
1. Do not use outside knowledge.
2. Do not invent rules, dates, fees, or percentages.
3. If the documents do not contain the answer, return
   "I don't know".
4. If a newer circular explicitly replaces an older rule,
   follow the newer circular.
5. If a newer circular changes only some clauses, do not
   assume that all older clauses are cancelled.
6. Write the answer in simple, clear language.
7. Select only the document sections that support your answer.
8. If the student asks whether a specific request, such as
   attendance condonation, will definitely be approved,
   return "I don't know" unless the documents explicitly
   confirm that student's approval.
9. Do not treat eligibility conditions as proof of approval.
   Explaining how to apply is not the same as confirming approval.
10. When a question asks for a calculated or table-based amount,
    include the exact amount if it is available in the documents.
11. For fee refunds, include both the refund percentage and
    the corresponding rupee amount when the document provides it.
12. If asked whether a student will get attendance condonation,
    do not predict approval. Explain that the Head of Department
    decides based on the application. If supported by the
    documents, explain the eligibility range, medical certificate,
    application deadline, and fee. Set dont_know to true because
    the individual decision cannot be predicted.

Return valid JSON with exactly these keys:
- answer: a plain-language answer
- source_indices: a list of relevant DOCUMENT numbers
- dont_know: true or false

If the answer is unsupported, use:
{{
  "answer": "I don't know",
  "source_indices": [],
  "dont_know": true
}}

DOCUMENT INFORMATION:
{context}

STUDENT QUESTION:
{question}
"""

    # Ask Gemini to generate a grounded answer
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    # Convert Gemini's JSON response into a Python dictionary
    
    # Convert Gemini's JSON response into a Python dictionary
    try:
        result = json.loads(response.text)

        answer = result.get("answer", "I don't know")
        source_indices = result.get("source_indices", [])
        dont_know = result.get("dont_know", True)

        if not isinstance(answer, str):
            raise ValueError("Invalid answer")

        if not isinstance(source_indices, list):
            raise ValueError("Invalid source indices")

        # Preserve helpful explanations for questions
        # where an individual decision cannot be predicted.
        if dont_know:
            if not answer.strip():
                answer = "I don't know"

            return {
                "answer": answer,
                "sources": [],
                "dont_know": True
            }

        if answer.strip().lower() == "i don't know":
            return {
                "answer": "I don't know",
                "sources": [],
                "dont_know": True
            }

        # Convert selected document numbers into citations
        sources = []

        for index in source_indices:
            if isinstance(index, int) and 0 <= index < len(results):
                document = {
                    "doc": results[index]["doc"],
                    "page": results[index]["page"]
                }

                if document not in sources:
                    sources.append(document)

        # Do not return an answer without supporting sources
        if not sources:
            return {
                "answer": "I don't know",
                "sources": [],
                "dont_know": True
            }

        return {
            "answer": answer,
            "sources": sources,
            "dont_know": False
        }

    except (json.JSONDecodeError, ValueError, TypeError):
        return {
            "answer": "I don't know",
            "sources": [],
            "dont_know": True
        }
