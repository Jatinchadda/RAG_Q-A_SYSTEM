import streamlit as st
from generator import RAGSystem
import tempfile
import re

st.set_page_config(page_title="RAG Chatbot", layout="wide")

# 🎨 Styling
st.markdown("""
<style>
.block-container { padding-top: 1rem; }

.user-msg {
    background: #4CAF50;
    color: white;
    padding: 12px;
    border-radius: 12px;
    margin: 8px 0;
    text-align: right;
    max-width: 70%;
    margin-left: auto;
}

.bot-msg {
    background: #1E1E1E;
    color: #EAEAEA;
    padding: 12px;
    border-radius: 12px;
    margin: 8px 0;
    max-width: 70%;
}

.source-box {
    background: #161B22;
    padding: 10px;
    border-radius: 8px;
    margin: 6px 0;
    font-size: 13px;
}

.sidebar-box {
    background: #161B22;
    padding: 10px;
    border-radius: 8px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)


def extract_used_sources(answer):
    matches = re.findall(r"\[(\d+)\]", answer)
    return sorted(set(int(m) for m in matches))


# 📂 SIDEBAR
with st.sidebar:
    st.title("📂 Document")

    uploaded_file = st.file_uploader("Upload PDF", type="pdf")

    if uploaded_file:
        st.markdown(
            f'<div class="sidebar-box">✅ Loaded:<br><b>{uploaded_file.name}</b></div>',
            unsafe_allow_html=True
        )

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []

    st.markdown("---")

    st.markdown("### 🧠 How it works")
    st.markdown("""
**RAG Q&A System**

• Document is split into chunks  
• Semantic search retrieves relevant parts  
• AI generates answers using only context  
• Responses include source citations  

⚠️ No hallucination — answers come strictly from your document
""")


# 🧠 MAIN
st.title("🤖 RAG AI Chatbot")

if uploaded_file:

    # Save file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        temp_path = tmp.name

    # Load RAG
    if "rag" not in st.session_state:
        with st.spinner("🔄 Processing document..."):
            st.session_state.rag = RAGSystem(temp_path)

        st.success("✅ Document uploaded successfully!")
        st.info("💬 You can now ask questions about your document.")

    # Chat state
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Input
    query = st.chat_input("Ask about your document...")

    if query:
        st.session_state.messages.append({
            "role": "user",
            "content": query
        })

        with st.spinner("🤖 Thinking..."):
            answer, docs = st.session_state.rag.answer(query)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "docs": docs
        })

    # Render chat
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(
                f'<div class="user-msg">🧑 {msg["content"]}</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f'<div class="bot-msg">🤖 {msg["content"]}</div>',
                unsafe_allow_html=True
            )

            if "docs" in msg and msg["docs"]:
                st.markdown("##### 📄 Sources")

                used_sources = extract_used_sources(msg["content"])

                for i in used_sources:
                    if i <= len(msg["docs"]):
                        doc = msg["docs"][i-1]

                        page = doc.metadata.get("page", 0) + 1
                        preview = doc.page_content[:150].replace("\n", " ")

                        st.markdown(
                            f"""
                            <div class="source-box">
                            <b>[{i}] Page {page}</b><br>
                            "{preview}..."
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

else:
    st.info("👈 Upload a PDF from the sidebar to start chatting")