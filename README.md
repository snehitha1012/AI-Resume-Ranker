# AI Resume Ranker

## Overview
AI Resume Ranker is a simple NLP-based application that compares resumes with a job description and ranks them based on similarity.

## Features
- Reads multiple resumes
- Compares resumes with a job description
- Calculates match score using TF-IDF and Cosine Similarity
- Displays the best matching resume
- Simple Streamlit interface

## Technologies Used
- Python
- Streamlit
- Scikit-learn

## Project Structure

AI_Resume_Ranker/
│
├── app.py
├── requirements.txt
├── job_description.txt
└── resumes/
    ├── resume1.txt
    ├── resume2.txt
    └── resume3.txt

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Output
The application ranks resumes based on their similarity to the job description and displays the best matching resume.