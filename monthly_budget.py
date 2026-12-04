print("Welcome to the Monthly Budget Calculator!")

while True:
    try:
        monthly_income = float(input("Enter your monthly income: "))
        if monthly_income < 0:
            print("Warning: income must be a valid non-negative number.")
            continue
        break
    except ValueError:
        print("Warning: income must be a valid non-negative number.")

while True:
    try:
        fixed_expenses = float(input("Enter your fixed expenses (such as rent and utilities): "))
        if fixed_expenses < 0:
            print("Warning: fixed expenses must be a valid non-negative number.")
            continue
        break
    except ValueError:
        print("Warning: fixed expenses must be a valid non-negative number.")

total_variable_expenses = 0.0
add_more = "yes"

while add_more == "yes":
    try:
        variable_expense = float(input("Enter a variable expense (such as groceries or entertainment): "))
        if variable_expense < 0:
            print("Warning: invalid entry; negative expense is not allowed.")
        else:
            total_variable_expenses += variable_expense
    except ValueError:
        print("Warning: invalid entry; please enter a valid number.")

    while True:
        add_more = input('Do you want to enter another variable expense ("yes" or "no")? ').strip().lower()
        if add_more in ("yes", "no"):
            break
        print('Please enter "yes" or "no".')

total_expenses = fixed_expenses + total_variable_expenses
remaining_budget = monthly_income - total_expenses

if remaining_budget > 0:
    print(f"Monthly savings (surplus): {remaining_budget:.2f}")
elif remaining_budget == 0:
    print("Your budget is balanced (break-even).")
else:
    deficit = abs(remaining_budget)
    print(f"Budget deficit: expenses exceeded income by {deficit:.2f}")
