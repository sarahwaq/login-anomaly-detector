import pandas as pd  # helps import pandas library for data manipulation and analysis

df = pd.read_csv("data/rba-dataset/rba-dataset.csv", nrows=100000)
# reads the CSV file + stores it in DataFrame "df"

print("--------------------------------")
print(df.shape)
print("--------------------------------")

print(df.columns)
print("--------------------------------")

print(df.dtypes)
print("--------------------------------")
print("Missing values in each column ->")
print(" ")
for col in df.columns:
    count = df[col].isnull().sum()
    if count > 0:
        print(f"{col:<25}: {count}")
    else:
        print(f"{col:<25}: 0")
