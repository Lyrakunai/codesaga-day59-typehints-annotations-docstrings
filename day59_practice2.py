#========================================================================
# Day59   PRACTICE
# Personal Expense Analysis System
#=========================================================================

def personal_expense_analysis(*expenses: int | float) -> int | float:
    """
    Calculate the total money spent from different bills.

    Args:
        *expenses (int | float): Different expense amounts.

    Returns:
        int | float: Total amount of all expenses.
    """
    total_expenses = sum(expenses)
    return total_expenses


todays_expenses = personal_expense_analysis(
    350, 737, 94.6, 393, 999, 3032, 55.6
)

annotations = personal_expense_analysis.__annotations__
docstrings = personal_expense_analysis.__doc__

print(todays_expenses)
print(annotations["expenses"])
print(annotations["return"])
print(docstrings)