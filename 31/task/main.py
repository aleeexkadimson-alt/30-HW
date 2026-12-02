def summarize_expenses(expenses):
    total = sum(expenses)
    count = len(expenses)
    return total,count

expenses = [12.5,7.5,12.5]

total,purchases = summarize_expenses(expenses)
print("Total spent:", total)
print("Punchases:", purchases)

empty_total,empty_purchases =summarize_expenses([])
print("Empty total:",empty_total)
print("Empty purchases",empty_purchases)
