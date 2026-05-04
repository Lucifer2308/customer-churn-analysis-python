import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('day29_churn_data.csv')

df['Churn'].value_counts().plot(kind='bar')

plt.title('Customer Churn Distribution')
plt.xlabel('Churn')
plt.ylabel('Count')
plt.show()

avg_charges = df.groupby('Churn')['MonthlyCharges'].mean()
print(avg_charges)
