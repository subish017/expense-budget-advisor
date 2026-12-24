# AI Productivity Samples

## 1. Summary (Monthly Expense Report)
- **Total Spending vs. Budget:** Expenses exceeded the monthly budget limit, triggering an automatic over-budget alert (e.g., over budget by ₹17,877.00 in the sample test dataset).
- **Top Cost Drivers:** Fixed living expenses and discretionary categories (Food/Dining and Shopping) accounted for the majority of the overrun.
- **Data Quality:** Over 60 transaction rows were processed, including edge cases like missing descriptions and varied formats, normalized cleanly using Pandas.
- **Recommended Action:** Cap variable dining/shopping expenses by 20–25% next month and track weekly totals instead of waiting for month-end.

## 2. Email (Submission Update to Campus Training)
**Subject:** Updated Generative AI Portfolio – AI-07 Personal Expense Budget Advisor

Hi Campus Training Team,

Thank you for the feedback on my Generative AI portfolio check for `subish017/expense-budget-advisor`.

I have updated the repository with all missing checklist items:
- Updated `README.md` with my name, course, and skills
- Added 5 prompt templates with before/after versions and scores (`prompts/prompt_templates.md`)
- Documented AI coding and bug fixes (`ai_coding/bug_fix_log.md`)
- Added productivity samples: summary, email, and slide outline (`productivity/productivity_samples.md`)
- Added my project reflection (`reflection.md`)

Live App Link: https://expense-budget-advisor-bnprkbecd4jjegxepgmj38.streamlit.app/

Please let me know if any further updates are needed.

Best regards,  
Sivasubish S

## 3. Slide Outline (5-Slide Project Presentation)
1. **Slide 1 — Title & Problem:** AI-07 Personal Expense Budget Advisor; why manual expense tracking fails and how AI makes budgeting actionable.
2. **Slide 2 — Solution & Architecture:** Streamlit frontend, Pandas CSV processing, Groq API (`openai/gpt-oss-20b`) backend, and Plotly charts.
3. **Slide 3 — Prompt Engineering & Testing:** Showing how structured before/after prompts improved accuracy and consistency across 60+ expense rows.
4. **Slide 4 — Challenges & Fixes:** Resolving `.env` vs. `st.secrets` deployment issues and handling malformed CSV rows.
5. **Slide 5 — Live Demo & Future Scope:** Live Streamlit app link, key learnings, and future additions like PDF bank statement parsing and recurring-bill alerts.
