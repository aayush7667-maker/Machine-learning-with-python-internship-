import pandas as pd

data = {
    "Name": ["Aayush", "Ram", "Sita", "Hari"],
    "Age": [18, 19, 18, 19],
    "Marks": [85, 72, 91, 65]
}

df = pd.DataFrame(data)
print(df["Name"])