import pandas as pd
import os
import kaggle

# authenticate kaggle
kaggle.api.authenticate()


kaggle.api.dataset_download_files("tunguz/online-retail-ii", path="data/raw", unzip=True)

os.makedirs("data/cleaned", exist_ok=True)
df = pd.read_csv("C:/Users/nyenp/OneDrive/Documents/online_retail_with_pandas/data/raw/online_retail_II.csv", encoding="latin1")

# print("This is the top 10 rows: ", df.head(10))
df["Customer ID"] = df["Customer ID"].replace(["", None], "Missing").fillna("Missing")
# missing_after = df['Customer ID'].isna().sum() + (df['Customer ID'].astype(str).str.strip() == '').sum()
# print(f"Missing or blank Customer IDs after replacement: {missing_after}")
# print(df['Customer ID'].isna().sum())  
# missing_before = df['Customer ID'].isna().sum() + (df['Customer ID'].astype(str).str.strip() == '').sum()
# print(f"Missing or blank Customer IDs before replacemengt: {missing_before}")
# remove invalid or zero prices
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])


df = df[df["Price"] > 0]

# print(df.head())
# print(df.info())
# print(df.describe())
# print(df['Description'].isna().sum())  

df["Description"] = df["Description"].replace(["", None], "MissingDesc").fillna("MissingDesc")

df['Year'] = df['InvoiceDate'].dt.year
df['Month'] = df['InvoiceDate'].dt.month
df['Day'] = df['InvoiceDate'].dt.day
df['DayOfWeek'] = df['InvoiceDate'].dt.dayofweek
df['WeekOfYear'] = df['InvoiceDate'].dt.isocalendar().week

