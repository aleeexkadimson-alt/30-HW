print()
def double_values(values):
    for i in range(len(values)):
        values[i] = values[i] * 2
numbers = [2, -3, 0, 1.5]
double_values(numbers)
print("Double values:", numbers)

empty = []
print("Empty values:", empty)
print()