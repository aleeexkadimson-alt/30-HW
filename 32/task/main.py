print()
def get_temperature_range(temperatures):
    minimum = min(temperatures)
    maximum = max(temperatures)
    different = maximum - minimum
    return minimum,maximum,different

temperature = [-3,7,2]

minimum,maximum,different = get_temperature_range(temperature)
print("Minimum temperature:", minimum)
print("Maximum temperature:", maximum)
print("Temperature range:", different)
print()