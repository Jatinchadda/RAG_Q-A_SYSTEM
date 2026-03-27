from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os


def load_and_split(path):
    documents = []

    if os.path.isdir(path):
        for file in os.listdir(path):
            if file.endswith(".pdf"):
                loader = PyPDFLoader(os.path.join(path, file))
                docs = loader.load()
                for d in docs:
                    d.metadata["source"] = file
                documents.extend(docs)
    else:
        loader = PyPDFLoader(path)
        docs = loader.load()
        for d in docs:
            d.metadata["source"] = os.path.basename(path)
        documents.extend(docs)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    return splitter.split_documents(documents)