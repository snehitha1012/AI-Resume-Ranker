import streamlit as st
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="AI Resume Ranker", page_icon="📄")

st.title("📄 AI Resume Ranker")

# Read Job Description
with open("job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read()

resume_folder = "resumes"

resume_names = []
resume_texts = []

# Read all resumes
for file in os.listdir(resume_folder):
    if file.endswith(".txt"):
        with open(os.path.join(resume_folder, file), "r", encoding="utf-8") as f:
            resume_names.append(file)
            resume_texts.append(f.read())

# Combine documents
documents = [job_description] + resume_texts
st.subheader("Debug")

st.write("Job Description:")
st.text(job_description)

for i, text in enumerate(resume_texts):
    st.write(f"Resume {i+1}:")
    st.text(text)

# Convert text into TF-IDF vectors
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(documents)

# Calculate similarity
scores = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

# Create ranking
results = list(zip(resume_names, scores))
results.sort(key=lambda x: x[1], reverse=True)

st.header("Resume Ranking")

for i, (name, score) in enumerate(results, start=1):
    st.write(f"**{i}. {name}**")
    st.progress(float(score))
    st.write(f"Match Score: **{score*100:.2f}%**")
    st.write("---")

best_resume = results[0][0]

st.success(f"🏆 Best Resume: {best_resume}")