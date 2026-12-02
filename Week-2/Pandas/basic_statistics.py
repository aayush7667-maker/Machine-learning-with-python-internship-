import pandas as pd

data = {
    "Name": ["Aayush", "Ram", "Sita", "Hari"],
    "Age": [18, 19, 18, 19],
    "Marks": [85, 72, 91, 65]
}

df = pd.DataFrame(data)

print(df["Marks"].mean())
print(df["Marks"].max())
print(df["Marks"].min())
print(df["Marks"].sum())
print(df["Marks"].count())