import os
import streamlit as st
from google import genai

st.title("Chemical Lab Safety Assistant")
chemical = st.text_input("Enter a chemical name (e.g., Acetone, Sulfuric Acid):")

models_to_try = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.6-flash",
    "gemini-3.7-flash",
    "gemini-3.8-flash",
]

if st.button("Get Safety Brief") and chemical:
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    with st.spinner("Checking safety guidelines..."):
        for m in models_to_try:
            try:
                response = client.models.generate_content(
                    model=m,
                    contents=f"List 3 key lab safety precautions and required PPE for handling {chemical} in bullet points.",
                )
                st.success(f"Answered using {m}")
                st.markdown(response.text)
                break
            except Exception:
                continue
        else:
            st.error("All models are busy right now. Please try again in 30 seconds.")