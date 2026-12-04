# Monthly Budget Calculator

A simple Python command-line program for calculating a monthly budget. It checks user inputs, separates fixed and variable expenses, calculates the remaining balance, and shows whether the budget ends in a surplus, break-even, or deficit.

---

## Key Features
* Input Validation: Checks that monthly income, fixed expenses, and variable expenses are valid non-negative numbers before processing.
* Fixed & Variable Expense Tracking: Separates recurring fixed costs from variable expenses entered one by one (yes / no).
* Budget Status Classification: Displays monthly savings (surplus), a balanced budget (break-even), or overspending (deficit).

---

## How It Works
1. Prompts for and validates monthly_income and fixed_expenses.
2. Loops through variable expenses while the user enters "yes", warning on invalid or negative values without adding them.
3. Computes total_expenses and remaining_budget = monthly_income - total_expenses.
4. Displays whether the result is a surplus, break-even, or deficit.

---

## How to Run
1. Clone the repository:
   `bash
   git clone [https://github.com/sashaangelsalloum-spec/cs-programming-practice.git](https://github.com/sashaangelsalloum-spec/cs-programming-practice.git)
   cd cs-programming-practice
