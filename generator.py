from retriever import VectorStore
from ingest import load_and_split
from dotenv import load_dotenv
import os
from google import genai

# 🔐 Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("❌ GEMINI_API_KEY not found in .env")

# 🔌 Gemini client
client = genai.Client(api_key=api_key)


def generate_answer(prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text.strip()


class RAGSystem:
    def __init__(self, path):
        chunks = load_and_split(path)

        self.store = VectorStore()
        self.store.build_index(chunks)

    def build_context(self, docs, max_chars=4000):
        context = ""

        for i, doc in enumerate(docs):
            page = doc.metadata.get("page", 0) + 1
            content = doc.page_content.strip()

            chunk = f"[{i+1}] (Page {page}) {content}\n\n"

            if len(context) + len(chunk) > max_chars:
                break

            context += chunk

        return context

    def answer(self, query):
        docs = self.store.search(query, k=8)

        context = self.build_context(docs)

        prompt = f"""
You are an expert AI assistant for document question answering.

STRICT RULES:
- Answer ONLY using the provided context
- Do NOT use outside knowledge
- If answer is not found, say:
  "This information is not available in the document."

Context:
{context}

Question: {query}

Instructions:
- Give a detailed explanation (6–10 lines)
- Use short paragraphs (2–3 lines each)
- Combine information from multiple sources if needed
- Include citations like [1], [2]
"""

        answer = generate_answer(prompt)

        return answer, docs