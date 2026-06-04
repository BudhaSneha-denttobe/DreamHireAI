def resume_prompt(resume_text, company, context):
    return f"""
You are an ATS resume expert.

Target company: {company}

Company hiring expectations:
{context}

Candidate resume:
{resume_text}

Tasks:
1. Give ATS score (0–100)
2. Missing skills for {company}
3. Resume improvement suggestions
4. ATS-friendly bullet point examples
"""
