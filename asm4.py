import pandas as pd

# Example DataFrames
inflation_df = pd.DataFrame({
    'Year': [2020, 2021],
    'Country': ['USA', 'India'],
    'Inflation': [1.2, 4.0]
})

gdp_df = pd.DataFrame({
    'Year': [2020, 2021, 2022],
    'Country': ['USA', 'India', 'USA'],
    'GDP': [21.4, 2.9, 22.0]
})

# Merge with outer join on "Year" and "Country"
merged_df = pd.merge(
    inflation_df,
    gdp_df,
    on=["Year", "Country"],
    how="outer"
)

print(merged_df)
