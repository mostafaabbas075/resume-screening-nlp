# Resume Screening Using NLP

## Overview
This project implements a **Resume Screening System** using NLP and embeddings. It allows HR teams or recruiters to automatically match resumes with job descriptions, rank candidates, and provide matching scores and highlighted skills.  

The system uses **Sentence Transformers** for embeddings and **cosine similarity** for ranking resumes.

---

## Features
- Load resumes (`.txt`, `.pdf`, `.docx`) and job descriptions (`.csv` or text).  
- Generate embeddings using pre-trained or custom-trained models.  
- Rank resumes based on a job description.  
- Display top matches with matching score and key snippets.  
- Simple Streamlit interface to upload resumes and input job requirements.  
- Bonus: Named Entity Recognition for extracting skills and experience.  
- "Scan" button to process a CV against a job description interactively.  

---

## Installation

# Clone the repository
git clone https://github.com/yourusername/resume-screening-nlp.git
cd resume-screening-nlp

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install required libraries
pip install -r requirements.txt

## Requirements:
- Python 3.9+
- streamlit
- sentence-transformers
- pandas
- scikit-learn
- docx2txt
- PyMuPDF (fitz)
- torch (with GPU support if available)

---

## Usage

# Run the Streamlit app
streamlit run streamlit_app.py

1. Upload a resume file (`.txt`, `.pdf`, `.docx`).  
2. Input a job description or requirements in the provided text box.  
3. Click the **Scan** button.  
4. View the matching score and top-ranked resumes.  
5. See highlighted skills that match the job description.  

---

## Example Job Description (AI Engineer)

We are looking for an AI Engineer to join our team. 
Requirements:
- Strong experience in Python and ML libraries (TensorFlow, PyTorch)
- Experience with NLP models and embeddings
- Knowledge of data preprocessing, feature engineering
- Familiarity with AI deployment pipelines
- Good problem-solving and communication skills

---

## Example Output

Uploaded CV: candidate_resume.pdf
Match Score: 85%
Strong match for: AI Engineer
Highlighted Skills: Python, PyTorch, NLP, Feature Engineering
Snippet: "Experienced in NLP model deployment using Python and PyTorch, familiar with data preprocessing..."

---

## Notes
- Ensure the model path is correct if using a custom-trained Sentence Transformer.  
- GPU support is optional but recommended for faster embedding computation.  
- Named Entity Recognition is a bonus and can be extended for more detailed skill extraction.  

---

## ✍️ Author  
Mostafa Abbas Saleh  
AI Student | NLP Practitioner

## 🙏 Acknowledgment  
Thanks to **Elevvo** for the valuable internship experience and professional training.
