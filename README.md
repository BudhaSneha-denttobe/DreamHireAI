DreamHireAI
here is demo link:https://dreamhireai.streamlit.app/

Optimize your resume, target your dream company, and get noticed by recruiters using AI.

Project Overview: DreamHireAI is an AI-powered, company-targeted resume optimization tool that helps job seekers enhance their resumes for maximum impact. Using RAG (Retrieval-Augmented Generation), the system compares your resume against successful examples from your desired company and provides actionable suggestions to improve ATS compatibility, skills relevance, and overall presentation.

How It Works:

Resume Upload: Users upload their existing resume (PDF, DOCX, or text).

Target Company Input: Users specify the company they aim to join (e.g., Amazon, Google, Microsoft).

RAG-Based Analysis:

<<<<<<< HEAD
Retrieves examples of successful resumes for the target company from a curated knowledge base.

Uses LLM-powered analysis to identify gaps, keyword mismatches, and formatting improvements.

Personalized Suggestions:

Skills to highlight or add

ATS-friendly keyword integration

Action verbs and quantifiable achievement recommendations

Resume structure and layout enhancements

Output: A revised resume and a report with improvement suggestions tailored to your dream company.

Key Features:

Company-specific resume suggestions

Skill gap identification and upskilling advice

ATS-friendly formatting guidance

LLM + RAG-powered intelligent recommendations

Optional multi-company targeting

Use Case / Benefits:

Job seekers can align their resumes with successful examples at their target company.

Increase chances of clearing ATS filters and getting noticed by recruiters.

Actionable insights for personal skill growth and resume improvement.

Future Enhancements:

Automated LinkedIn profile optimization

Integration with job portals for real-time skill gap recommendations

Resume scoring dashboard with metrics per company

## Notes

- Do not run with `python app.py`.
- If you see `missing ScriptRunContext`, it means the app was started outside Streamlit.
- Ensure `.env` contains `GROQ_API_KEY` if you are using the Groq LLM.

## Deploying to Streamlit Cloud

1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **New app**.
3. Choose your GitHub repo: `BudhaSneha-denttobe/DreamHireAI`.
4. Set branch to `master` and main file to `app.py`.
5. Add a secret key in Streamlit Cloud secrets:
   - `GROQ_API_KEY=your_api_key_value`
6. Deploy the app.

## Run locally

```powershell
python -m streamlit run app.py
```

If the `streamlit` command is not found, use:

```powershell
python -m streamlit run app.py
```

## Important

This is a Streamlit app, not a static GitHub Pages site. GitHub Pages cannot run `app.py` or any Python server app.
