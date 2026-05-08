# Given df containing columns "Sector" , "Revenue" , and "Profit" ,
# show how to group data by sector and compute average revenue and
# total profit.

import pandas as pd

# Example: Sample DataFrame
data = {
    'Sector': ['Tech', 'Tech', 'Finance', 'Finance', 'Retail'],
    'Revenue': [100, 150, 200, 250, 300],
    'Profit': [10, 20, 30, 40, 50]
}

df = pd.DataFrame(data)

# Group by 'Sector' and calculate average revenue and total profit
result = df.groupby('Sector').agg(
    avg_revenue=pd.NamedAgg(column='Revenue', aggfunc='mean'),
    total_profit=pd.NamedAgg(column='Profit', aggfunc='sum')
).reset_index()

print(result)
