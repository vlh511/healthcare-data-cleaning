import pandas as pd

df = pd.read_csv("healthcare_dataset.csv")
print("Evvel:", len(df))

df = df.drop_duplicates()
print("Sonra:", len(df))
df["Name"] = df["Name"].str.title()
print(df["Name"].head())
print("Yeni tekrar:", df.duplicated().sum())
df["Date of Admission"] = pd.to_datetime(df["Date of Admission"])
df["Discharge Date"] = pd.to_datetime(df["Discharge Date"])

df["Days"] = (df["Discharge Date"] - df["Date of Admission"]).dt.days

print(df.dtypes)
print(df["Days"].describe())
print(df["Billing Amount"].describe())
print("Menfi:", (df["Billing Amount"] < 0).sum())
df["Negative Bill"] = df["Billing Amount"] < 0
print(df["Negative Bill"].sum())

df.to_csv("healthcare_clean.csv", index=False)
print("Saxlanildi")
