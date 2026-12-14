import pandas as pd

df = pd.read_csv('messy_finance.csv')
print("Before:", df.shape)
print(df.isnull().sum())

# Clean
df = df.drop_duplicates()
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df = df.dropna(subset=['Date'])
df['Revenue'] = df['Revenue'].fillna(0)
df['Expense'] = df['Expense'].fillna(0)
df['Profit'] = df['Revenue'] - df['Expense']
df['Month'] = df['Date'].dt.to_period('M').astype(str)

print("After:", df.shape)
print(df)
df.to_csv('cleaned_finance.csv', index=False)
print("Saved cleaned file!")
import matplotlib.pyplot as plt

# Chart 1 - Monthly Profit
monthly = df.groupby('Month')['Profit'].sum()
monthly.plot(kind='bar', title='Monthly Profit')
plt.show()

# Chart 2 - Expense by Category
df.groupby('Category')['Expense'].sum().plot(kind='bar', title='Expense by Category')
plt.show()