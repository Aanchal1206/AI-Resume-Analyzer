
# 🤖 CareerAI - AI Resume Screener
import streamlit as st
import pandas as pd
import PyPDF2
import docx2txt
import nltk
import string
import plotly.express as px

from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
# NLTK DOWNLOAD
try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

try:
    nltk.data.find("corpora/stopwords")
except LookupError:
    nltk.download("stopwords")
# PAGE CONFIG
st.set_page_config(
    page_title="CareerAI",
    page_icon="🤖",
    layout="wide"
)
# SESSION STATE
if "all_candidates" not in st.session_state:
    st.session_state.all_candidates = []
# CUSTOM CSS
st.markdown("""
<style>

/* BACKGROUND*/
.stApp {
    background: linear-gradient(
        135deg,
        #020617,
        #071226,
        #020617
    );
    color: white;
}

/* HIDE STREAMLIT */

header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/*PADDING*/

.block-container {
    padding-top: 2rem;
    padding-left: 4rem;
    padding-right: 4rem;
    padding-bottom: 3rem;
}

/*TEXT*/

h1, h2, h3, h4, h5, h6 {
    color: white !important;
}

p, label, div, span {
    color: #cbd5e1;
}

/* LOGO */

.logo {
    font-size: 34px;
    font-weight: 800;
    color: white;
    margin-bottom: 20px;
}

/* HERO TITLE */

.hero-title {
    font-size: 64px;
    font-weight: 800;
    line-height: 1.1;
    text-align: center;
    margin-top: 20px;
    color: white;
}

/* HIGHLIGHT */

.hero-highlight {
    color: #3b82f6;
}

/*SUBTITLE */

.hero-subtitle {
    text-align: center;
    font-size: 20px;
    max-width: 900px;
    margin: auto;
    margin-top: 20px;
    color: #94a3b8;
    line-height: 1.7;
}

/*SECTION TITLE */

.section-title {
    font-size: 28px;
    font-weight: 700;
    margin-top: 40px;
    margin-bottom: 18px;
    color: white;
}

/*UPLOAD BOX*/

[data-testid="stFileUploader"] {
    background: rgba(15, 23, 42, 0.95);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 18px;
    padding: 18px;
}

[data-testid="stFileUploader"] * {
    color: white !important;
}

/*BUTTON */

.stButton > button {
    width: 100%;
    height: 56px;
    border-radius: 14px;
    border: none;
    background: linear-gradient(
        135deg,
        #2563eb,
        #3b82f6
    );
    color: white !important;
    font-size: 17px;
    font-weight: 700;
}

.stButton > button:hover {
    background: linear-gradient(
        135deg,
        #1d4ed8,
        #2563eb
    );
}

/*METRICS */

[data-testid="metric-container"] {
    background: rgba(15, 23, 42, 0.95);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 20px;
}

/* METRIC TEXT*/

[data-testid="metric-container"] * {
    color: white !important;
}

/* TABS */

.stTabs {
    margin-top: 30px;
}

.stTabs [role="tablist"] {
    gap: 12px;
}

.stTabs [role="tab"] {
    background: rgba(15, 23, 42, 0.95);
    color: white !important;
    border-radius: 14px;
    padding: 12px 24px;
    font-size: 17px;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(
        135deg,
        #2563eb,
        #3b82f6
    ) !important;
    color: white !important;
}

/*DATAFRAME */

[data-testid="stDataFrame"] {
    border-radius: 16px;
    overflow: hidden;
}

/* RESPONSIVE */

@media screen and (max-width: 768px) {

    .hero-title {
        font-size: 40px;
    }

    .hero-subtitle {
        font-size: 17px;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)
# HERO SECTION

st.markdown("""
<div class="logo">
🤖 CareerAI
</div>

<div class="hero-title">
Unlock Your
<span class="hero-highlight">
Career Potential
</span>
with AI
</div>

<div class="hero-subtitle">
Analyze resumes, identify skill gaps,
improve ATS score, compare candidates,
and discover career opportunities using AI.
</div>
""", unsafe_allow_html=True)


# JOB ROLES

job_roles = {

    "Data Analyst": [
        "excel",
        "sql",
        "python",
        "tableau",
        "power bi",
        "pandas"
    ],

    "Web Developer": [
        "html",
        "css",
        "javascript",
        "react",
        "wordpress",
        "nodejs"
    ],

    "AI/ML Engineer": [
        "python",
        "tensorflow",
        "pytorch",
        "machine learning",
        "deep learning",
        "numpy"
    ],

    "Software Engineer": [
        "java",
        "c++",
        "python",
        "git",
        "algorithms",
        "data structures"
    ],

    "Cloud Engineer": [
        "aws",
        "docker",
        "linux",
        "kubernetes",
        "terraform"
    ],

    "Cybersecurity Analyst": [
        "network security",
        "ethical hacking",
        "penetration testing",
        "firewall",
        "cryptography"
    ],

    "UI/UX Designer": [
        "figma",
        "wireframing",
        "prototype",
        "user research",
        "design thinking"
    ],

    "Mobile App Developer": [
        "flutter",
        "dart",
        "firebase",
        "android",
        "kotlin"
    ],

    "Data Scientist": [
        "python",
        "machine learning",
        "statistics",
        "pandas",
        "numpy",
        "matplotlib"
    ]
}


# ROLE TIPS

role_tips = {

    "Data Analyst":
        "Improve SQL, dashboard building, and Power BI skills.",

    "Web Developer":
        "Build responsive React projects and backend APIs.",

    "AI/ML Engineer":
        "Practice TensorFlow, deep learning, and ML deployment.",

    "Software Engineer":
        "Focus on DSA, Git, OOPs, and problem-solving.",

    "Cloud Engineer":
        "Learn AWS deployment and Docker containerization.",

    "Cybersecurity Analyst":
        "Practice ethical hacking and penetration testing labs.",

    "UI/UX Designer":
        "Improve Figma, prototyping, and user research skills.",

    "Mobile App Developer":
        "Build Flutter apps and learn Firebase integration.",

    "Data Scientist":
        "Strengthen statistics and machine learning concepts."
}


# PREPROCESS TEXT
def preprocess_text(text):

    text = text.lower()

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    tokens = nltk.word_tokenize(text)

    stop_words = set(stopwords.words("english"))

    filtered_tokens = [

        word for word in tokens

        if word not in stop_words
    ]

    return " ".join(filtered_tokens)
# READ FILE
def read_file(uploaded_file):

    text = ""

    if uploaded_file.name.endswith(".pdf"):

        pdf_reader = PyPDF2.PdfReader(uploaded_file)

        for page in pdf_reader.pages:

            text += page.extract_text() or ""

    elif uploaded_file.name.endswith(".docx"):

        text = docx2txt.process(uploaded_file)

    return text

# EXTRACT NAME

def extract_candidate_name(text, filename):

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    invalid_words = [
        "resume",
        "professional resume",
        "cv",
        "curriculum vitae"
    ]

    for line in lines[:10]:

        clean = line.lower()

        if clean in invalid_words:
            continue

        words = line.split()

        if (
            2 <= len(words) <= 4
            and all(
                word.replace("-", "").isalpha()
                for word in words
            )
        ):
            return line.title()

    return filename.split(".")[0]

# ROLE MATCHING
def suggest_job_role(resume_text, top_n=3):

    resume_text = preprocess_text(resume_text)

    role_scores = {}

    for role, skills in job_roles.items():

        skills_text = " ".join(skills)

        vectorizer = TfidfVectorizer()

        tfidf_matrix = vectorizer.fit_transform(
            [skills_text, resume_text]
        )

        score = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0] * 100

        role_scores[role] = round(score, 2)

    sorted_roles = sorted(
        role_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return sorted_roles[:top_n]

# SKILL GAP ANALYSIS

def skill_gap_analysis(resume_text, role):

    resume_text = preprocess_text(resume_text)

    required_skills = job_roles[role]

    matched = []
    missing = []

    for skill in required_skills:

        if skill.lower() in resume_text:
            matched.append(skill)
        else:
            missing.append(skill)

    return matched, missing
# ATS SCORE
def calculate_ats_score(matched, total):

    if total == 0:
        return 0

    return round(
        (len(matched) / total) * 100,
        2
    )
# TABS


tab1, tab2 = st.tabs([
    "📄 Resume Analyzer",
    "📊 HR Dashboard"
])

# RESUME ANALYZER

with tab1:

    st.markdown("""
    <div class="section-title">
    📄 Upload Resume
    </div>
    """, unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "Upload PDF or DOCX resumes",
        type=["pdf", "docx"],
        accept_multiple_files=True
    )

if st.button("🚀 Analyze Resume"):

    # Clear old candidates
    st.session_state.all_candidates = []

    if uploaded_files:


            for uploaded_file in uploaded_files:

                resume_text = read_file(uploaded_file)

                candidate_name = extract_candidate_name(
                    resume_text,
                    uploaded_file.name
                )

                top_roles = suggest_job_role(resume_text)

                best_role = top_roles[0][0]

                matched, missing = skill_gap_analysis(
                    resume_text,
                    best_role
                )

                ats_score = calculate_ats_score(
                    matched,
                    len(job_roles[best_role])
                )

                st.session_state.all_candidates.append({

                    "Candidate":
                        candidate_name,

                    "Suggested Role":
                        best_role,

                    "ATS Score":
                        ats_score
                })

                st.markdown("---")

                st.subheader(f"👤 {candidate_name}")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "ATS Score",
                        f"{ats_score}%"
                    )

                with col2:
                    st.metric(
                        "Matched Skills",
                        len(matched)
                    )

                with col3:
                    st.metric(
                        "Missing Skills",
                        len(missing)
                    )

                st.progress(ats_score / 100)

                st.write("### 🎯 Suggested Role")

                st.success(best_role)

                
                # GRAPH
            

                role_df = pd.DataFrame(
                    top_roles,
                    columns=[
                        "Role",
                        "Match Percentage"
                    ]
                )

                fig = px.bar(
                    role_df,
                    x="Role",
                    y="Match Percentage",
                    text_auto=True
                )

                fig.update_layout(
                    plot_bgcolor="#020617",
                    paper_bgcolor="#020617",
                    font_color="white"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )
                # MATCHED SKILLS
                st.write("### ✅ Matched Skills")

                if matched:

                    st.success(
                        ", ".join(matched)
                    )

                else:

                    st.warning(
                        "No matched skills found."
                    )

           
                # MISSING SKILLS
              

                st.write("### ❌ Missing Skills")

                if missing:

                    st.error(
                        ", ".join(missing)
                    )

                else:

                    st.success(
                        "No missing skills."
                    )
                # TIPS
                st.write("### 🛠 Improvement Tips")

                st.info(
                    role_tips.get(
                        best_role,
                        "Keep improving your skills."
                    )
                )
            else:
                  st.warning(
                "Please upload at least one resume."
            )
# HR DASHBOARD
with tab2:

    st.markdown("""
    <div class="section-title">
    📊 HR Dashboard
    </div>
    """, unsafe_allow_html=True)

    if len(st.session_state.all_candidates) > 0:

        hr_df = pd.DataFrame(
            st.session_state.all_candidates
        )

        hr_df = hr_df.sort_values(
            by="ATS Score",
            ascending=False
        )

        st.dataframe(
            hr_df,
            use_container_width=True
        )

        fig2 = px.bar(
            hr_df,
            x="Candidate",
            y="ATS Score",
            text_auto=True,
            color="ATS Score"
        )

        fig2.update_layout(
            plot_bgcolor="#020617",
            paper_bgcolor="#020617",
            font_color="white"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    else:

        st.info(
            "No candidates analyzed yet."
        )