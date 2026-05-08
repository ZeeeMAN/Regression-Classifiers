import time

# --- Setup ---
# Set the target profit for the system to achieve.
TARGET_PROFIT = 100

# Initialize the current profit at the start.
current_profit = 0

# A counter to simulate a potential loss condition after a few iterations.
iteration_count = 0

print(f"Profit Alert System Started. Target profit is ${TARGET_PROFIT}.")
print("-" * 30)

# --- Simulation Loop ---
# The while loop will continue as long as the current profit is less than the target.
while current_profit < TARGET_PROFIT:
    print(f"Current Profit: ${current_profit}")

    # Simulate a sudden loss condition. In a real-world scenario, this might be
    # triggered by a market event or a specific data point.
    # Here, we'll trigger it after 3 iterations.
    if iteration_count == 3:
        print("ALERT: A significant market downturn has occurred!")
        # Set the profit to a negative value to simulate a loss.
        current_profit = -20

    # This is the core logic for the profit alert.
    # If the profit drops below zero, we hit our stop-loss condition.
    if current_profit < 0:
        print("---")
        print(f"Loss detected! Current Profit: ${current_profit}")
        print("Breaking the simulation to prevent further losses.")
        # Use the 'break' statement to exit the while loop immediately.
        break

    # If no loss occurred, simulate a profit increase.
    # In a real system, this would be a real-time data feed.
    current_profit += 10
    iteration_count += 1

    # Pause for a second to make the simulation easy to follow.
    time.sleep(1)

print("-" * 30)

# --- Final Status Check ---
# After the loop has ended, check the final profit to determine the outcome.
if current_profit >= TARGET_PROFIT:
    print(f"SUCCESS: Target profit of ${TARGET_PROFIT} reached! Final Profit: ${current_profit}")
else:
    print("FAILURE: Simulation stopped due to a loss.")

