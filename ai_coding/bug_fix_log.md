# AI Coding Work: Code + Bug Found and Fixed

## Context
While building the Personal Expense Budget Advisor (`app.py`) using Python, Streamlit, Pandas, and the Groq API (`openai/gpt-oss-20b`), I encountered bugs related to reading API keys during deployment and handling edge cases in uploaded CSV files.

## Bug Found #1: Missing/Unconfigured API Key Crash
- **Symptom:** App threw a `KeyError` or `AuthenticationError` when deployed to Streamlit Community Cloud without a local `.env` file.
- **Root Cause:** Local development used `python-dotenv` (`.env`), while Streamlit Community Cloud reads secrets from `st.secrets`.
- **Broken Code (Before):**
```python
import os
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])
```
- **Fixed Code (After):**
```python
import os
import streamlit as st
from groq import Groq

api_key = st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("Missing GROQ_API_KEY. Please add it to Streamlit Secrets.")
    st.stop()

client = Groq(api_key=api_key)
```
- **Result:** The app now works smoothly both locally and on Streamlit Community Cloud, and handles missing keys gracefully without crashing.

## Bug Found #2: Unhandled Edge Cases in CSV Amounts
- **Symptom:** Non-numeric strings or blank cells in the uploaded CSV caused `TypeError` when calculating total spend.
- **Fixed Code:** Used `pd.to_numeric(df["amount"], errors="coerce").fillna(0)` before summing expenses.
- **Result:** All 60+ rows in `data/monthly_expenses.csv` (including edge cases) process cleanly without errors.
