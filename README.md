# 🤖 RAG Document Q&A Chatbot

A production-ready **Retrieval-Augmented Generation (RAG)** chatbot that allows users to upload documents and ask questions with accurate, citation-backed answers.

---

## 🚀 Features

* 📄 Upload any PDF document
* 🔍 Semantic search using Sentence Transformers
* 🧠 Retrieval-Augmented Generation (RAG) pipeline
* 🤖 Answers powered by Google Gemini (2.5 Flash)
* 📌 Source-backed responses with citations + preview snippets
* ⚠️ No hallucination — answers strictly from document context
* 💬 Interactive chatbot UI built with Streamlit
* 🧾 Explainable AI with transparent evidence

---

## 🧠 How It Works

1. 📄 Document is split into smaller chunks
2. 🔢 Embeddings are generated using Sentence Transformers
3. ⚡ FAISS performs fast vector similarity search
4. 🎯 Top relevant chunks are retrieved
5. 🤖 Gemini generates answers using ONLY retrieved context
6. 📌 Sources are displayed with page numbers and preview text

---

## 📸 Demo

> Upload a PDF → Ask questions → Get grounded answers with citations

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/Jatinchadda/RAG_Q-A_SYSTEM.git
cd RAG_Q-A_SYSTEM
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Add API Key

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

---

### 5. Run the App

```bash
streamlit run app.py
```

---

## 🏗️ Tech Stack

* **Python**
* **Streamlit**
* **LangChain**
* **FAISS**
* **Sentence Transformers**
* **Google Gemini API (2.5 Flash)**

---

## 💼 Key Highlights

* Built a Retrieval-Augmented Generation (RAG) system for document-based Q&A
* Implemented semantic search using Sentence Transformers + FAISS
* Reduced hallucinations by grounding responses in retrieved context
* Designed an explainable AI system with citation-backed answers
* Developed an interactive chatbot UI using Streamlit

---

## 📌 Future Improvements

* 📂 Multi-document support
* 💾 Chat history persistence
* 🔍 Highlight exact answer text in PDF
* ☁️ Deployment (Streamlit Cloud / AWS / Docker)

---

## 👨‍💻 Author

**Jatin Chadda**

🔗 GitHub: https://github.com/Jatinchadda/RAG_Q-A_SYSTEM

💼 LinkedIn: https://www.linkedin.com/in/jatin-chadda-071574288/

---

## ⭐ If you found this useful, give it a star!
