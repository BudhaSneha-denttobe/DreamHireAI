import streamlit as st
from langchain_groq import ChatGroq
from pypdf import PdfReader
from dotenv import load_dotenv
import os

# ---------------- SETUP ----------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

st.set_page_config(page_title="Company-Targeted Resume Analyzer", layout="centered")

st.title("🎯 Company-Targeted Resume Analyzer (RAG)")

if not GROQ_API_KEY:
    st.error(
        "GROQ_API_KEY is missing. Add it to your `.env` locally or set it as a Streamlit Cloud secret."
    )
    st.stop()

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0.3
)

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi 👋 How can I help you with your resume and career goals?"}
    ]

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "company_context" not in st.session_state:
    st.session_state.company_context = ""

# ---------------- COMPANY SELECTION ----------------
company = st.selectbox(
    "Select Target Company",
    ["Amazon", "Google", "Microsoft", "Meta", "Netflix", "Any Tech Company"]
)

company_knowledge = {
    "Amazon": """
Amazon focuses on:
- Strong DSA and problem solving
- Scalable backend systems
- AWS fundamentals
- Leadership Principles
- Impact-driven projects
""",
    "Google": "Strong algorithms, system design, ML, and problem solving",
    "Microsoft": "Backend, cloud, OOPs, system design",
    "Meta": "DSA, system design, scalable systems",
    "Netflix": "Distributed systems, backend, cloud",
    "Any Tech Company": "Core CS, projects, problem solving"
}

st.session_state.company_context = company_knowledge[company]

# ---------------- RESUME UPLOAD ----------------
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    st.session_state.resume_text = text
    st.success("Resume uploaded successfully")

# ---------------- CHAT UI ----------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask anything about your resume, skills, ATS, or career...")

if user_input and st.session_state.resume_text:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    full_prompt = f"""
You are a smart career assistant and ATS resume expert.

Your behavior rules:
- If user asks skills needed → explain skills for the target company
- If user asks where to improve → analyze gaps from resume
- If user asks ATS friendly → clearly say YES/NO with reasons
- If user asks based on interest → give personalized roadmap
- Be friendly, clear, and honest

Target company:
{company}

Company expectations:
{st.session_state.company_context}

Candidate resume:
{st.session_state.resume_text}

User question:
{user_input}

Answer like a helpful mentor.
"""

    response = llm.invoke(full_prompt).content

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)

elif user_input and not st.session_state.resume_text:
    st.warning("Please upload your resume first 📄")

st.caption("💡 Try asking: skills needed, ATS check, improvement areas, roadmap, interest-based guidance")
