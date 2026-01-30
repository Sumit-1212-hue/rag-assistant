import streamlit as st
from src.ingestion import build_vectorstore
from src.rag_pipeline import answer_question
import tempfile

st.set_page_config(page_title="RAG Document Assistant", layout="centered")

st.title("📄 RAG-based Document Assistant")
st.write("Upload a PDF and ask questions grounded in the document.")

uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.read())
        temp_path = tmp.name


    with st.spinner("Processing document..."):
        vectorstore = build_vectorstore(temp_path)

    st.success("Document processed successfully!")

    question = st.text_input("Ask a question about the document:")
    if question:
        with st.spinner("Generating answer..."):
            answer = answer_question(vectorstore, question)
        st.subheader("Answer")
        st.write(answer)
