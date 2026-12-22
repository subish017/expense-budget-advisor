import json
import os
import pandas as pd
import plotly.express as px
import streamlit as st
from groq import Groq

# --- Page Config ---
st.set_page_config(page_title="Personal Expense Budget Advisor", page_icon="💰", layout="wide")
st.title("💰 Personal Expense Budget Advisor")
st.caption(
    "General budgeting tips only — not professional financial advice. "
    "Do not upload account numbers, UPI IDs, or confidential personal data."
)

REQUIRED_COLUMNS = ["date", "description", "amount", "payment_mode", "category"]
VALID_CATEGORIES = {"Food", "Travel", "Bills", "Shopping", "Health", "Other"}
MODEL_NAME = "openai/gpt-oss-20b"


# --- Groq Client ---
def get_groq_client():
    api_key = st.secrets.get("GROQ_API_KEY") if "GROQ_API_KEY" in st.secrets else os.getenv("GROQ_API_KEY")
    if not api_key:
        st.error("GROQ_API_KEY not found. Add it to `.streamlit/secrets.toml` or environment variables.")
        st.stop()
    return Groq(api_key=api_key)


def load_prompt(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def categorize_blank_rows(client: Groq, df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["category"] = df["category"].fillna("").astype(str).str.strip()
    blank_mask = df["category"] == ""
    blank_df = df[blank_mask]

    if blank_df.empty:
        return df

    # Send ONLY index and description (never the whole CSV)
    payload = [
        {"index": int(idx), "description": str(row["description"])}
        for idx, row in blank_df.iterrows()
    ]

    system_prompt = load_prompt("prompts/categorize_prompt.txt")
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": json.dumps(payload)},
            ],
            temperature=0,
        )
        raw_text = response.choices[0].message.content.strip()
        # Strip accidental markdown fences if present
        if raw_text.startswith("```"):
            raw_text = raw_text.split("```")[1].replace("json", "").strip()
        results = json.loads(raw_text)

        for item in results:
            idx = item.get("index")
            cat = item.get("category", "Other")
            if idx in df.index:
                df.at[idx, "category"] = cat if cat in VALID_CATEGORIES else "Other"
    except Exception as e:
        st.warning(f"AI categorization encountered an issue ({e}). Blank rows defaulted to 'Other'.")
        df.loc[blank_mask, "category"] = "Other"

    return df


def generate_budget_advice(client: Groq, category_totals: pd.Series, total_spend: float, budget: float) -> str:
    budget_gap = budget - total_spend
    status = "under budget" if budget_gap >= 0 else "over budget"

    # Provide ONLY pandas-calculated totals to the LLM
    summary_data = {
        "monthly_budget_inr": round(float(budget), 2),
        "total_spend_inr": round(float(total_spend), 2),
        "budget_gap_inr": round(float(abs(budget_gap)), 2),
        "status": status,
        "category_totals_inr": {k: round(float(v), 2) for k, v in category_totals.items()},
    }

    system_prompt = load_prompt("prompts/advice_prompt.txt")
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": json.dumps(summary_data)},
            ],
            temperature=0.4,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Could not generate AI advice right now: {e}"


# --- UI Sidebar & Upload ---
with st.sidebar:
    st.header("1. Upload & Budget")
    uploaded_file = st.file_uploader("Upload monthly_expenses.csv", type=["csv"])
    monthly_budget = st.number_input("Monthly Budget (INR)", min_value=1000.0, value=25000.0, step=500.0)

if uploaded_file is None:
    st.info("Upload `monthly_expenses.csv` from the sidebar to begin.")
    st.stop()

# --- Validate CSV ---
try:
    raw_df = pd.read_csv(uploaded_file)
except Exception as e:
    st.error(f"Could not read CSV file: {e}")
    st.stop()

if raw_df.empty:
    st.error("The uploaded CSV file is empty.")
    st.stop()

missing_cols = [col for col in REQUIRED_COLUMNS if col not in raw_df.columns]
if missing_cols:
    st.error(f"Missing required columns: {', '.join(missing_cols)}")
    st.stop()

raw_df["amount"] = pd.to_numeric(raw_df["amount"], errors="coerce")
if raw_df["amount"].isna().any():
    st.warning("Some rows had invalid amounts and were converted to 0.")
    raw_df["amount"] = raw_df["amount"].fillna(0)

st.subheader("Uploaded Data Preview")
st.dataframe(raw_df.head(10), use_container_width=True)

# --- Run Analysis ---
if st.button("Categorize & Analyze Budget", type="primary"):
    client = get_groq_client()

    with st.spinner("Categorizing blank rows with Groq AI..."):
        categorized_df = categorize_blank_rows(client, raw_df)

    # CRITICAL AI RULE: All math done strictly with pandas
    total_spend = float(categorized_df["amount"].sum())
    budget_gap = monthly_budget - total_spend
    category_totals = (
        categorized_df.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
    )

    # Metrics & Over-Budget Warning
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Spend (INR)", f"₹{total_spend:,.2f}")
    col2.metric("Monthly Budget (INR)", f"₹{monthly_budget:,.2f}")
    col3.metric("Remaining / Gap (INR)", f"₹{budget_gap:,.2f}")

    if total_spend > monthly_budget:
        st.error(f"⚠️ Over budget by ₹{abs(budget_gap):,.2f}!")
    else:
        st.success(f"✅ Within budget! You have ₹{budget_gap:,.2f} left.")

    # Pie Chart (only positive category totals for valid pie chart)
    positive_totals = category_totals[category_totals > 0].reset_index()
    positive_totals.columns = ["category", "amount"]

    c_left, c_right = st.columns(2)
    with c_left:
        st.subheader("Spend by Category")
        if not positive_totals.empty:
            fig = px.pie(positive_totals, names="category", values="amount", title="Category Breakdown")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No positive category totals to plot.")

    with c_right:
        st.subheader("AI Budget Advice")
        with st.spinner("Generating saving opportunities and summary..."):
            advice = generate_budget_advice(client, category_totals, total_spend, monthly_budget)
        st.write(advice)

    st.subheader("Categorized Expenses")
    st.dataframe(categorized_df, use_container_width=True)

    csv_bytes = categorized_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Categorized CSV",
        data=csv_bytes,
        file_name="categorized_expenses.csv",
        mime="text/csv",
    )