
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

        results = []

        for index, score in enumerate(scores):
            if score > 0:
                result = self.chunks[index].copy()
                result["score"] = float(score)

                # Give priority to newer circulars
                doc_name = result["doc"]

                if "circular" in doc_name.lower():
                    result["score"] += 0.15

                results.append(result)

        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return results[:top_k]
