
import pandas as pd
import numpy as np

# Example DataFrame
data = {
    'Country': ['USA', 'USA', 'India', 'India', 'India'],
    'Unemployment_rate': [5.0, np.nan, 7.5, np.nan, 8.0]
}

df = pd.DataFrame(data)

# Fill missing values in "Unemployment_rate" with the mean for each "Country"
df['Unemployment_rate'] = df.groupby('Country')['Unemployment_rate'].transform(
    lambda x: x.fillna(x.mean())
)

print(df)
