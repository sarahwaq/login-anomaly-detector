import pandas as pd  # helps import pandas library for data manipulation and analysis

df = pd.read_csv("data/rba-dataset/rba-dataset.csv", nrows=100000)
# reads the CSV file + stores it in DataFrame "df"

LABEL_WIDTH = 35
# so the ':' looks nicer

print("--------------------------------")
print("Rows, columns in the dataset ->")
print(" ")
print(df.shape)
print("--------------------------------")
print("Column labels ->")
print(" ")
print(df.columns)
print("--------------------------------")
print("Column datatypes ->")
print(" ")
print(df.dtypes)
print("--------------------------------")
print("Missing values in each column ->")
print(" ")

for col in df.columns:
    count = df[col].isnull().sum()
    print(f"{col:<{LABEL_WIDTH}}: {count}")


print("--------------------------------")
attk_lbl = "Logins from known attacker IPs"
tkovr_lbl = "Flagged account takeovers"
per_attack_ips = df["Is Attack IP"].mean() * 100
per_acc_takeovers = df["Is Account Takeover"].mean() * 100
takeover_count = df["Is Account Takeover"].sum()
print(f"{attk_lbl:<{LABEL_WIDTH}}: {df['Is Attack IP'].sum()} [{per_attack_ips:.2f}%]")
print(f"{tkovr_lbl:<{LABEL_WIDTH}}: {takeover_count} [{per_acc_takeovers:.2f}%]")

print("--------------------------------")
usr_lbl = "Number of unique users"
avg_log_lbl = "Average number of logins per user"
lg_log_lbl = "Largest number of logins per user"

print(f"{usr_lbl:<{LABEL_WIDTH}}: {df['User ID'].nunique()}")
logins = df["User ID"].value_counts()

print(f"{avg_log_lbl:<{LABEL_WIDTH}}: {logins.mean():.2f}")
print(f"{lg_log_lbl:<{LABEL_WIDTH}}: {logins.max()}")
