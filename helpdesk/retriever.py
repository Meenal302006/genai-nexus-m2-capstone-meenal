
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class DocumentRetriever:
    def __init__(self, chunks):
        self.chunks = chunks

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2)
        )

        self.chunk_texts = [chunk["text"] for chunk in chunks]
        self.vectors = self.vectorizer.fit_transform(self.chunk_texts)

    def search(self, question, top_k=3):
        question_vector = self.vectorizer.transform([question])
        scores = cosine_similarity(question_vector, self.vectors)[0]

        clause_match = re.search(
            r"\b(?:clause\s*)?(\d+\.\d+)\b",
            question.lower()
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
                    result["score"] += 1.0

            if "circular" in result["doc"].lower():
                result["score"] += 0.15

            if result["score"] > 0:
                results.append(result)

        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return results[:top_k]
