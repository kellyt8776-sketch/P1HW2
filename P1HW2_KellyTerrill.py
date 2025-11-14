print("This program calculates and displays travel expenses")

# Ask user for inputs
budget = int(input("Enter Budget: "))
destination = int(input("Enter your travel destination: "))

gas = int(input("How much do you think you will spend on gas? "))
hotel = int(input("Approximately, how much will you need for accommodation/hotel? "))
food = int(input("Last, how much do you need for food? "))

# Calculate total expenses and remaining balance
total_expenses = gas + hotel + food
remaining_balance = budget - total_expenses

# Display results
print("------------Travel Expenses------------")
print("Location:", destination)
print("Initial Budget:", budget)

print("Fuel:", gas)
print("Accommodation:", hotel)
print("Food:", food)

print("Remaining Balance:", remaining_balance)
