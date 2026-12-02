import pandas as pd
df = pd.DataFrame({
    "City": ["Kathmandu", "Pokhara", "Kathmandu", "Lalitpur", "Pokhara"]
})

print(df["City"].unique())
print(df["City"].nunique())