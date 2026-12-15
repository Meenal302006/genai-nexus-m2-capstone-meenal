
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class DocumentRetriever:
    def __init__(self, chunks):
        self.chunks = chunks

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            sublinear_tf=True,
            stop_words="english"
        )

        self.chunk_texts = [chunk["text"] for chunk in chunks]
        self.vectors = self.vectorizer.fit_transform(self.chunk_texts)

    def search(self, question, top_k=3):
        question_vector = self.vectorizer.transform([question])
        scores = cosine_similarity(question_vector, self.vectors)[0]
        question_lower = question.lower()

        clause_match = re.search(
            r"\b(?:clause\s*)?(\d+\.\d+)\b",
            question_lower
        )

        requested_clause = (
            clause_match.group(1) if clause_match else None
        )

        results = []

        for index, score in enumerate(scores):
            result = self.chunks[index].copy()
            result["score"] = float(score)

            if requested_clause:
                clause_pattern = (
                    r"(?<!\d)"
                    + re.escape(requested_clause)
                    + r"(?!\d)"
                )

                if re.search(clause_pattern, result["text"]):
                    result["score"] += 2.0

            route_terms = (
                (
                    ("attendance", "condonation", "end-semester exam", "end semester exam"),
                    ("circular_ac-07",)
                ),
                (
                    ("photocopy", "answer script", "examination session", "exam session",
                     "forenoon", "afternoon"),
                    ("circular_ex-03",)
                ),
                (
                    ("credits", "degree", "cgpa", "percentage", "clause"),
                    ("academic_regulations",)
                ),
                (
                    ("refund", "withdraw", "tuition", "late fee", "days after", "fees"),
                    ("fee_and_refund",)
                )
            )

            for terms, document_fragments in route_terms:
                if any(term in question_lower for term in terms):
                    doc_lower = result["doc"].lower()
                    if any(fragment in doc_lower for fragment in document_fragments):
                        result["score"] += 0.8

            if result["score"] > 0:
                results.append(result)

        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return results[:top_k]
