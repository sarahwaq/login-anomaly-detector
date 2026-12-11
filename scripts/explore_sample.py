import pandas as pd  # helps import pandas library for data manipulation and analysis

df = pd.read_csv("data/rba-dataset/rba-dataset.csv", nrows=100000)
# reads the CSV file + stores it in DataFrame "df"

print("--------------------------------")
print("rows, columns in the dataset ->")
print(df.shape)
print("--------------------------------")
print("column labels ->")
print(df.columns)
print("--------------------------------")
print("column datatypes ->")
print(df.dtypes)
print("--------------------------------")
print("Missing values in each column ->")
print(" ")

for col in df.columns:
    count = df[col].isnull().sum()
    print(f"{col:<31}: {count}")


print("--------------------------------")
attk_lbl = "Logins from known attacker IPs"
tkovr_lbl = "Flagged account takeovers"
per_attack_ips = df["Is Attack IP"].mean() * 100
per_acc_takeovers = df["Is Account Takeover"].mean() * 100
print(f"{attk_lbl:<31}: {df['Is Attack IP'].sum()} [{per_attack_ips:.2f}%]")
print(f"{tkovr_lbl:<31}: {df['Is Account Takeover'].sum()} [{per_acc_takeovers:.2f}%]")
