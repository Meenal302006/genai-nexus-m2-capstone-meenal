
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class DocumentRetriever:
    def __init__(self, chunks):
        self.chunks = chunks

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2)
        )

        self.chunk_texts = [
            chunk["text"] for chunk in chunks
        ]

        self.vectors = self.vectorizer.fit_transform(
            self.chunk_texts
        )

    def search(self, question, top_k=3):
        question_vector = self.vectorizer.transform([question])

        scores = cosine_similarity(
            question_vector,
            self.vectors
        )[0]

        ranked_indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:
            if scores[index] > 0:
                result = self.chunks[index].copy()
                result["score"] = float(scores[index])
                results.append(result)

        return results
