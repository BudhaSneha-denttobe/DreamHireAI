# Company-Targeted Resume Analyzer (RAG)

This Streamlit app must be launched with the Streamlit CLI.

## Run

```powershell
streamlit run app.py
```

If the `streamlit` command is not found, use:

```powershell
python -m streamlit run app.py
```

## Notes

- Do not run with `python app.py`.
- If you see `missing ScriptRunContext`, it means the app was started outside Streamlit.
- Ensure `.env` contains `GROQ_API_KEY` if you are using the Groq LLM.
