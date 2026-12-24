# Prompt Templates (5 Prompts — Before / After & Scores)

## 1. Expense Categorization
- **Before (v1):** "Categorize these expenses into groups."
- **After (v2):** "You are a personal finance assistant. Classify each expense row from the CSV into exactly one category: Food, Transport, Rent, Utilities, Entertainment, Shopping, Healthcare, or Other. Return the result as valid JSON with keys `description`, `amount`, and `category`. Handle edge cases like ambiguous merchant names by mapping them to `Other`."
- **Measured Result / Score:** Before: 6/10 (inconsistent category names, prose instead of JSON). After: **9.5/10** (valid JSON output, consistent categories across 60+ rows).

## 2. Monthly Budget Advice
- **Before (v1):** "Give me advice on my spending."
- **After (v2):** "Analyze the summarized monthly expense table (in INR) and the user's monthly budget limit. Identify the top 3 overspending categories, calculate exact rupee savings targets for each, and give 3 actionable, realistic steps to get back under budget."
- **Measured Result / Score:** Before: 5/10 (generic tips like "spend less"). After: **9/10** (specific rupee figures tied directly to the user's uploaded data).

## 3. Anomaly & Edge-Case Detection
- **Before (v1):** "Find weird expenses in this CSV."
- **After (v2):** "Scan the provided expense CSV for anomalies: duplicate entries, negative or zero amounts, missing categories, and outliers greater than 3x the category average. List each issue in a Markdown table with Row #, Description, Issue, and Suggested Fix."
- **Measured Result / Score:** Before: 6/10 (missed zero/duplicate values). After: **9/10** (caught the injected edge cases in `data/monthly_expenses.csv`).

## 4. Savings Goal Planner
- **Before (v1):** "How do I save money for a laptop?"
- **After (v2):** "Given a savings goal of ₹50,000 in 6 months and current monthly surplus/deficit from the expense summary, produce a month-by-month savings schedule table showing required monthly savings, discretionary cuts needed, and fallback timeline if income stays fixed."
- **Measured Result / Score:** Before: 5.5/10 (no math or timeline). After: **9/10** (clear monthly schedule with accurate arithmetic).

## 5. Executive Spending Summary
- **Before (v1):** "Summarize my expenses."
- **After (v2):** "Write a 5-bullet executive summary of the user's monthly finances in INR. Include: (1) total spent vs. budget, (2) over/under budget status, (3) highest spending category, (4) lowest category, and (5) one priority action for next month. Keep under 120 words."
- **Measured Result / Score:** Before: 6.5/10 (too long, missed budget comparison). After: **9.5/10** (concise, scannable, under word limit).
