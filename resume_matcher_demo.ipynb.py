# streamlit_app.py

import streamlit as st
import os
import fitz
import docx2txt
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# ----------------------
# Load pre-trained model
# ----------------------
@st.cache_resource
def load_model():
    model_name = "all-MiniLM-L6-v2"
    return SentenceTransformer(model_name)

model = load_model()

# ----------------------
# Helper functions
# ----------------------
def read_resume(file):
    if file.type == "application/pdf":
        doc = fitz.open(stream=file.read(), filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    elif file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        return docx2txt.process(file)
    elif file.type == "text/plain":
        return file.read().decode("utf-8")
    else:
        st.warning("Unsupported file type")
        return ""

def compute_match_score(cv_text, job_text):
    embeddings = model.encode([cv_text, job_text])
    score = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
    return score

# ----------------------
# Streamlit UI
# ----------------------
st.title("Resume Screening System")
st.write("Upload your resume and provide a job description to see match score.")

uploaded_file = st.file_uploader("Upload CV (PDF, DOCX, TXT)", type=["pdf", "docx", "txt"])
job_text = st.text_area("Enter Job Description", height=150)

# ----------------------
# Scan Button
# ----------------------
if st.button("Scan"):
    if not uploaded_file or not job_text:
        st.warning("Please upload a CV and enter a job description first.")
    else:
        cv_text = read_resume(uploaded_file)
        if len(cv_text) < 50:
            st.warning("Resume seems too short to process.")
        else:
            score = compute_match_score(cv_text, job_text)
            st.success(f"Match Score: {score*100:.2f}%")
            
            st.subheader("Resume Snippet")
            snippet = cv_text[:500].replace("\n", " ")
            st.write(snippet)
