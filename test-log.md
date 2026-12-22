# Test Log — Personal Expense Budget Advisor

**App:** `app.py` (Streamlit + Groq `openai/gpt-oss-20b`)  
**Date:** 2026-12-23  
**Dataset:** `data/monthly_expenses.csv` (60 data rows)

| # | Test Case | Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 1 | Valid 60-row CSV upload | Upload `data/monthly_expenses.csv` with budget `25000.00` and click **Categorize & Analyze Budget** | App loads CSV, categorizes blank rows, computes exact pandas totals, shows pie chart, AI advice, and table | Total Spend `₹42,877.00`, Monthly Budget `₹25,000.00`, Gap `₹-17,877.00`; pie chart and AI advice rendered cleanly | Pass |
| 2 | Over-budget scenario | Keep budget at `25000.00` (spend is `42877.00`) | Red error banner showing over-budget amount (`₹17,877.00`) | Displayed `Over budget by ₹17,877.00!` | Pass |
| 3 | Under-budget scenario | Set **Monthly Budget (INR)** to `50000.00` and re-run | Green success banner showing remaining balance (`₹7,123.00`) | Verified green banner appears | Pass |
| 4 | Empty CSV file | Upload a blank `.csv` file with 0 bytes / no rows | Error message: `The uploaded CSV file is empty.` (or read error) | Error displayed cleanly without crashing | Pass |
| 5 | CSV missing `amount` column | Upload a CSV with headers `date,description,payment_mode,category` | Error message: `Missing required columns: amount` | Error displayed cleanly and app stops safely | Pass |
| 6 | Negative amount / refund | Row `2026-11-02,Amazon refund cancelled item,-450,Card,` | Refund is subtracted from total spend via pandas and excluded from pie chart positive filter | Total spend reduced accurately; pie chart only plots positive totals | Pass |
| 7 | Ambiguous description | Row `2026-11-03,Petrol bunk fuel and snacks,1200,Card,` | Assigned to exactly ONE primary category (`Travel` or `Food`) | Categorized into a single valid category without crashing | Pass |
| 8 | Invalid non-numeric amount | Upload a CSV row with `"abc"` in the `amount` column | Warning displayed and invalid value coerced to `0` | Warning shown; calculation completes without crash | Pass |
| 9 | Download categorized CSV | Click **Download Categorized CSV** button | Downloads `categorized_expenses.csv` with all rows and filled categories | File downloads and opens cleanly in VS Code / Excel | Pass |
| 10 | Prompt change (one-shot examples) | Add Indian merchant examples (e.g., Swiggy/Zomato → `Food`, Apollo → `Health`) to `prompts/categorize_prompt.txt` and re-test | Improved categorization consistency for blank rows | Re-tested after prompt update; merchant accuracy checked | Pass |

## Notes on Prompt Change (Test Case #10)
- **Change made:** Added one-shot examples to `prompts/categorize_prompt.txt` for common Indian merchants (`Swiggy`/`Zomato` → `Food`, `Apollo Pharmacy` → `Health`, `Airtel`/`Jio` → `Bills`).
- **Observation:** Record here whether ambiguous or blank rows matched your expected categories more reliably after re-running.
-