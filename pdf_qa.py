import os
import streamlit as st
from pypdf import PdfReader
from google import genai

st.title("SDS Document Q&A Assistant")
uploaded_file = st.file_uploader("Upload a Safety Data Sheet (PDF)", type="pdf")
question = st.text_input("Ask a question (e.g., What is the flash point or required PPE?):")

models_to_try = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.6-flash",
    "gemini-3.7-flash",
    "gemini-3.8-flash",
]

if st.button("Ask Document") and uploaded_file and question:
    reader = PdfReader(uploaded_file)
    pdf_text = "\n".join(page.extract_text() or "" for page in reader.pages)

    prompt = f"""Answer ONLY using the Safety Data Sheet text below.
If the answer is not in the document, say "Not found in this document."

Document:
{pdf_text[:30000]}

Question: {question}"""

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    with st.spinner("Reading PDF and finding the answer..."):
        for m in models_to_try:
            try:
                response = client.models.generate_content(model=m, contents=prompt)
                st.success(f"Answered using {m} ({len(reader.pages)} pages read)")
                st.markdown(response.text)
                break
            except Exception:
                continue
        else:
            st.error("All models are busy right now. Please try again in 30 seconds.")