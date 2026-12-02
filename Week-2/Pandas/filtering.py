import pandas as pd
df = pd.DataFrame({
    "Name": ["Aayush", "Ram", "Sita", "Hari"],
    "Marks": [85, 72, 91, 65],
    "Age": [18, 19, 18, 19]
})

filtered_data = df[(df["Marks"] >= 70) & (df["Marks"] <= 90)]
print(filtered_data)