"""Step 1: login data ka sample banana. Chalao: python src/explore.py"""
import pandas as pd

PATH = "data/raw/rba-dataset.csv"
SIZE = 500_000  # ek baar mein itni rows (file bahut badi hai)

# Pass 1: jin users ka account takeover hua unki ID nikalo
bad = set()
for c in pd.read_csv(PATH, usecols=["User ID", "Is Account Takeover"], chunksize=SIZE):
    bad.update(c.loc[c["Is Account Takeover"], "User ID"])
print("Takeover wale users:", len(bad))

# Pass 2: unke saare logins + lagbhag 1% baaki users
parts = []
for c in pd.read_csv(PATH, chunksize=SIZE):
    parts.append(c[c["User ID"].isin(bad) | (c["User ID"] % 100 == 0)])
df = pd.concat(parts)
df.to_csv("data/processed/sample.csv", index=False)

print("Sample size:", df.shape)
print(df.dtypes)
print("\nTakeover logins:", df["Is Account Takeover"].sum())
print("Attack IP %:", round(df["Is Attack IP"].mean() * 100, 2))
print("\nTop countries:\n", df["Country"].value_counts().head(10))
print("\nDevice types:\n", df["Device Type"].value_counts())
