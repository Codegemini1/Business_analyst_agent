import pandas as pd

# Create the data
data = {
    "date": ["2024-01", "2024-02", "2024-03", "2024-04", "2024-05"],
    "sales": [1000, 1200, 900, 1500, 1300],
    "profit": [200, 250, 150, 300, 270],
    "customers": [50, 60, 40, 70, 65]
}

# Create DataFrame
df = pd.DataFrame(data)

# Export to CSV
df.to_csv("sample.csv", index=False)

print("CSV file saved as output.csv")