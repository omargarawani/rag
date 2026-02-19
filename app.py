import streamlit as st
import requests

BACKEND_URL = "https://43c4-34-136-144-229.ngrok-free.app"
API_KEY = "secret123"

st.set_page_config(page_title="Ask Your PDF", layout="centered")
st.title("📄 Ask Anything About Your PDF")
st.subheader("1️⃣ Upload PDF")

uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

if uploaded_file:
    with st.spinner("Uploading PDF..."):
        files = {
            "file": (uploaded_file.name, uploaded_file, "application/pdf")
        }

        res = requests.post(
            f"{BACKEND_URL}/upload_pdf",
            files=files,
            timeout=120
        )

    if res.status_code == 200:
        st.success("PDF uploaded successfully!")
        st.session_state["pdf_uploaded"] = True
    else:
        st.error(res.text)
st.subheader("2️⃣ Ask a Question")

question = st.text_input("Ask anything about the PDF")

if st.button("Ask"):
    if not st.session_state.get("pdf_uploaded"):
        st.warning("Please upload a PDF first")
    elif not question.strip():
        st.warning("Please enter a question")
    else:
        with st.spinner("Thinking..."):
            res = requests.post(
                f"{BACKEND_URL}/summarize",
                json={"query": question},
                headers={
                    "Content-Type": "application/json"
                },
                timeout=120
            )

        if res.status_code == 200:
            st.subheader("📌 Answer")
            st.write(res.json()["answer"])
        else:
            st.error(res.text)
