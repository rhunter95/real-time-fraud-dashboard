import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('data/fraud_transactions.csv')

# Risk Scoring
df['risk_level'] = df['amount'].apply(
    lambda x: 'High Risk' if x > 5000 else 'Normal'
)

# KPIs
total_transactions = len(df)
total_revenue = df['amount'].sum()
fraud_rate = (df['status'] == 'Declined').mean() * 100
high_risk_count = (df['risk_level'] == 'High Risk').sum()

print("\nREAL-TIME FRAUD & RISK DASHBOARD")
print(f"Total Transactions: {total_transactions}")
print(f"Total Transaction Volume: ${total_revenue}")
print(f"Fraud/Declined Rate: {fraud_rate:.2f}%")
print(f"High Risk Transactions: {high_risk_count}")

# Fraud Alerts
alerts = df[
    (df['amount'] > 5000) &
    (df['status'] == 'Declined')
]

print("\nFRAUD ALERTS")
print(alerts[['transaction_id', 'region', 'amount']])

# Save alerts
alerts.to_csv('alerts/high_risk_alerts.csv', index=False)

# Chart 1 — Transactions by Status
status_counts = df['status'].value_counts()

plt.figure(figsize=(5,4))
status_counts.plot(kind='bar')

plt.title('Approved vs Declined Transactions')
plt.xlabel('Status')
plt.ylabel('Count')

plt.tight_layout()
plt.savefig('images/status_monitoring.png')

# Chart 2 — High Risk Transactions by Region
high_risk = df[df['risk_level'] == 'High Risk']

region_risk = high_risk.groupby('region')['amount'].sum()

plt.figure(figsize=(6,4))
region_risk.plot(kind='bar')

plt.title('High Risk Transactions by Region')
plt.xlabel('Region')
plt.ylabel('High Risk Amount')

plt.tight_layout()
plt.savefig('images/high_risk_regions.png')

# Chart 3 — Transaction Volume by Region
region_volume = df.groupby('region')['amount'].sum()

plt.figure(figsize=(6,4))
region_volume.plot(kind='bar')

plt.title('Transaction Volume by Region')
plt.xlabel('Region')
plt.ylabel('Transaction Amount')

plt.tight_layout()
plt.savefig('images/transaction_volume.png')

print("\nDashboard charts and alerts generated.")
