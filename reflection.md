# Reflection — Generative AI Portfolio

## What I Learned
Building the Personal Expense Budget Advisor (`AI-07`) taught me how to turn a simple LLM API call into a working, deployed web application. The biggest lesson was **prompt engineering**: small changes like specifying the exact output format, providing role context, and defining edge-case rules turned vague AI replies into reliable, structured results.

## Challenges Faced
- **Environment & Deployment:** Setting up Git/PowerShell and understanding how secrets work differently locally (`.env`) versus on Streamlit Community Cloud (`st.secrets`).
- **Data Edge Cases:** Making sure my CSV parsing handled messy or incomplete rows before sending data to the model.

## What I Would Improve Next
- Add automatic PDF/receipt parsing so users don't have to upload CSVs manually.
- Include month-over-month trend charts and email alerts when spending crosses 80% of the monthly budget.
- Experiment with additional evaluation metrics to score AI budget advice automatically.
