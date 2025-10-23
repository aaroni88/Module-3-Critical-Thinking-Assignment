# Prompt user for meal cost
meal_cost_input = input("Enter the cost of your meal: $")
meal_cost = float(meal_cost_input)

# Calculate tip and tax
tip = meal_cost * 0.18
tax = meal_cost * 0.07
total = meal_cost + tip + tax

# Display breakdown
print("\n--- Meal Summary ---")
print(f"Meal cost: ${meal_cost:.2f}")
print(f"Tip (18%): ${tip:.2f}")
print(f"Tax (7%): ${tax:.2f}")
print(f"Total amount due: ${total:.2f}")
