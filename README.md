# Statistical Decision Support

## Overview

In this project, I used statistical testing to validate business assumptions instead of relying on observations. The goal was to compare different customer groups and check whether the differences were statistically significant.

---

## Dataset

Bank Customer Churn Prediction Dataset

---

## Tools Used

- Python
- Pandas
- SciPy

---

## Project Structure

```
Statistical-Decision-Support/
│
├── data/
├── output/
│   └── statistical_summary.txt
├── src/
│   └── statistics.py
├── README.md
└── requirements.txt
```

---

## Business Questions

- Do customers who churn have a different average age?
- Do customers who churn have a different average account balance?

---

## Results

- Customers who churn are significantly older on average.
- Customers who churn have significantly higher account balances.
- Both hypothesis tests resulted in a p-value less than 0.05, so the null hypothesis was rejected.

---

## What I Learned

- Framing business hypotheses
- Null vs Alternative Hypothesis
- Independent t-test
- Understanding p-values
- Making data-driven decisions using statistics

---

## Conclusion

This project showed how statistical testing helps support business decisions with evidence instead of assumptions.