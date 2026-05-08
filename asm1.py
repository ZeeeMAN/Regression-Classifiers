import pandas as pd

# Example: Create a sample DataFrame
data = {
    'Year': [2020, 2020, 2021, 2021, 2021],
    'Country': ['USA', 'USA', 'India', 'India', 'India'],
    'GDP': [21.4, 21.4, 2.9, 2.9, 3.0],
    'Inflation': [1.2, 1.2, 4.0, 4.0, 5.0]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# Remove duplicate rows based on "Year" and "Country" columns
df_no_duplicates = df.drop_duplicates(subset=["Year", "Country"])

print("\nDataFrame after removing duplicates based on 'Year' and 'Country':")
print(df_no_duplicates)


