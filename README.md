CareerAI - AI Resume Analyzer
Overview

CareerAI is an AI-powered Resume Screening and ATS Analysis platform built using Python, Streamlit, and Scikit-learn. The system analyzes resumes, recommends suitable job roles, identifies skill gaps, calculates ATS scores, and helps recruiters compare candidates through an HR dashboard.

The project leverages Natural Language Processing (NLP), TF-IDF Vectorization, and Cosine Similarity to perform intelligent resume-to-role matching.

Features
📄 Resume Analysis
Upload PDF and DOCX resumes
Automated resume text extraction
Candidate name extraction
Resume preprocessing using NLP techniques
🎯 Job Role Recommendation
AI/ML Engineer
Data Scientist
Data Analyst
Software Engineer
Web Developer
Cloud Engineer
Cybersecurity Analyst
UI/UX Designer
Mobile App Developer
📊 ATS Score Calculation
Resume skill matching
ATS compatibility score
Candidate ranking
🔍 Skill Gap Analysis
Matched skills detection
Missing skills identification
Personalized improvement suggestions
📈 HR Dashboard
Candidate comparison
ATS score ranking
Recruitment insights
Interactive visualizations
Machine Learning Concepts Used
TF-IDF Vectorization

Converts resume text and job-role requirements into numerical vectors.

Cosine Similarity

Measures similarity between candidate skills and job-role requirements.

Natural Language Processing (NLP)
Text Cleaning
Tokenization
Stopword Removal
Resume Text Processing
Tech Stack
Programming Language
Python
Libraries
Streamlit
Scikit-learn
Pandas
NLTK
Plotly
PyPDF2
Docx2Txt
Concepts
Machine Learning
Natural Language Processing
Text Similarity
ATS Scoring
Data Visualization
Project Workflow
Upload Resume
      ↓
Extract Resume Text
      ↓
Preprocess Text
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity Matching
      ↓
Role Recommendation
      ↓
ATS Score Calculation
      ↓
Skill Gap Analysis
      ↓
HR Dashboard
Project Structure
AI_Resume_Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
└── screenshots/
Installation
Clone Repository
git clone https://github.com/Aanchal1206/AI-Resume-Analyzer.git
Move Into Folder
cd AI-Resume-Analyzer
Install Dependencies
pip install -r requirements.txt
Run Application
streamlit run app.py
Future Improvements
BERT-based semantic skill matching
Resume ranking using advanced ML models
Resume summarization using LLMs
Interview recommendation system
Job description matching
Resume improvement suggestions using Generative AI
Author

Aanchal Pathak

B.Tech Artificial Intelligence & Data Science
JG University





