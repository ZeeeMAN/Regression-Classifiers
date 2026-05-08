import pandas as pd

# Example DataFrame
data = {
    'Country': ['A', 'B', 'C', 'D'],
    'Inflation': [2.5, 5.3, 1.8, 4.0]
}
df = pd.DataFrame(data)

# Sort by "Inflation" in descending order and reset the index
df_sorted = df.sort_values(by='Inflation', ascending=False).reset_index(drop=True)

print(df_sorted)
