import pandas as pd

data = {
    "Name": ["Aayush", "Ram", "Sita", "Hari"],
    "Age": [18, 19, 18, 19],
    "Marks": [85, 72, 91, 65]
}

df = pd.DataFrame(data)
#data_sorted = df.sort_values("Marks")  ascending order.
data_sorted = df.sort_values("Marks", ascending=False ) #descending order
print(data_sorted)