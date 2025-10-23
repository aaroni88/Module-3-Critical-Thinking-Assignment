# Ask user for current time and wait duration
current_hour_input = input("What is the current hour (0–23)? ")
wait_hours_input = input("How many hours until the alarm should go off? ")

current_hour = int(current_hour_input)
wait_hours = int(wait_hours_input)

# Calculate alarm time using modulo to wrap around 24-hour clock
alarm_time = (current_hour + wait_hours) % 24

# Display result
print(f"\nAlarm will go off at hour: {alarm_time} (24-hour format)")
