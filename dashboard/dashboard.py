import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Severity": ["High", "Medium", "Low"],
    "Count": [1, 1, 1]
}

df = pd.DataFrame(data)

plt.figure(figsize=(6,4))
plt.bar(df["Severity"], df["Count"])

plt.title("Security Vulnerabilities")
plt.xlabel("Severity")
plt.ylabel("Count")

plt.savefig("dashboard/security_dashboard.png")

print("Dashboard Generated Successfully!")
