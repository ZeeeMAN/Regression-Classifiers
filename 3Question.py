# Define a list of all economic indicators, some of which are irrelevant for this specific analysis.
all_indicators = [
    "GDP Growth",
    "Unemployment Rate",
    "Inflation (CPI)",
    "Stock Market Index",
    "Consumer Confidence Index",
    "Retail Sales",
    "Housing Starts",
    "Temperature in London", # This is an irrelevant indicator.
    "Manufacturing PMI",
    "Interest Rates",
    "Number of movies released this year" # Another irrelevant indicator.
]

# Define a list of indicators that are considered "relevant" for our filter.
relevant_indicators = [
    "GDP Growth",
    "Unemployment Rate",
    "Inflation (CPI)",
    "Consumer Confidence Index",
    "Retail Sales",
    "Manufacturing PMI",
    "Interest Rates"
]

print("--- Economic Indicator Analysis ---")
print("Filtering for relevant economic indicators...\n")

# Iterate through the list of all indicators.
for indicator in all_indicators:
    # Check if the current indicator is NOT in the list of relevant indicators.
    if indicator not in relevant_indicators:
        # If it's not, print a message and use 'continue' to skip the rest of the loop for this item.
        print(f"Skipping irrelevant indicator: '{indicator}'")
        continue

    # If the 'continue' statement was not executed, the code below will run.
    # This means the indicator is relevant.
    print(f"Analyzing relevant indicator: '{indicator}'")

print("\n--- Filter complete ---")
