# Mini Expense Tracker Utility
# Add expense function
def add_expense(expenses, amount, category="general"):
    try:
        amount = float(amount)
        expenses.append({
            "amount":amount,
            "category":category
        })
    except:
        print("Amount must be a number")
    else:
        print("Add is successful")
    return expenses

# do total expense
def total_expense(expenses, category=None):
    sum=0
    if category is not None:
        for expense in expenses:
            if expense["category"]==category:
                sum+=expense["amount"]
        return sum
    else:
        for expense in expenses:
            sum+= expense["amount"]
        return sum


def highest_expense_with_try(expenses):
    try:
        # Sort and immediately access the first element [0]
        return sorted(expenses, key=lambda item: item["amount"], reverse=True)[0]
    except IndexError:
        # An IndexError occurs if you try to access [0] on an empty list
        print("Error: The expenses list is empty.")
        return None

# Example with an empty list
highest_expense_with_try([])
# Output: Error: The expenses list is empty.


expense1 = add_expense([],20,category="egg")
expense2 = add_expense(expense1,90,category="egg")
expense3 = add_expense(expense2,10,category="egg")
expense4 = add_expense(expense3,100,category="apple")
# print(expense3)
# print(total_expense(expense4,category="egg"))
# print(total_expense(expense4))
highest_expense([])
# print(highest_expense(expense4))


