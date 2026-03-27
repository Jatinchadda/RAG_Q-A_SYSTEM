import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


class VectorStore:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.documents = []

    def build_index(self, docs):
        self.documents = docs

        embeddings = self.model.encode(
            [doc.page_content for doc in docs]
        )

        embeddings = np.array(embeddings).astype("float32")

        self.index = faiss.IndexFlatL2(embeddings.shape[1])
        self.index.add(embeddings)

    def search(self, query, k=8):
        query_embedding = self.model.encode([query]).astype("float32")

        _, indices = self.index.search(query_embedding, k)

        return [self.documents[i] for i in indices[0]]