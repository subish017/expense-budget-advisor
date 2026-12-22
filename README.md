# Personal Expense Budget Advisor

An AI-powered expense categorizer and budget advisor built with Python, Streamlit, and Groq.

## Live Demo
https://expense-budget-advisor-bnprkbecd4jjegxepgmj38.streamlit.app

## Problem Statement
Manually categorizing monthly expenses and spotting overspending across messy CSV statements is time-consuming. This app automates blank/ambiguous row categorization with an LLM while keeping all financial math strictly accurate using pandas.

## Dataset Source
- `data/monthly_expenses.csv` (60-row sample monthly expense dataset in INR).

## AI Workflow & Model
- **Model:** `openai/gpt-oss-20b` (via Groq API)
- **System Prompts:**
  - `prompts/categorize_prompt.txt`: Assigns each blank row to a single expense category.
  - `prompts/advice_prompt.txt`: Generates practical saving suggestions and budget summaries based on pandas-computed totals.

## Test Results & Prompt Improvement
- 10/10 test cases passed (documented in `test-log.md`), covering valid 60-row CSV upload, over/under-budget banners, empty CSV handling, missing `amount` column, negative refunds, ambiguous descriptions, non-numeric amounts, and CSV download.
- **Prompt improvement:** Added one-shot Indian merchant examples (`Swiggy`/`Zomato` → `Food`, `Apollo Pharmacy` → `Health`, `Airtel`/`Jio` → `Bills`) to `prompts/categorize_prompt.txt` for more consistent categorization.

## Responsible AI Checks
- Displays a clear disclaimer that outputs are general budgeting tips only, not professional financial advice.
- Reminds users not to upload bank account numbers, UPI IDs, or confidential personal data.
- Keeps API keys out of GitHub using `.gitignore` and Streamlit Community Cloud Secrets.
-
