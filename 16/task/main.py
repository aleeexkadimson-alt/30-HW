print()
def get_neighbours(number):
    return( number - 1, number + 1)

result = get_neighbours(8)
print("Neighbours:", result)