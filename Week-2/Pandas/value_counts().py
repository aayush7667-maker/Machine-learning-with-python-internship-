import pandas as pd 
df = pd.DataFrame({
    "Color": ["Red", "Blue", "Red", "Green", "Blue", "Red"]
})
print(df["Color"].value_counts())