"""Step 2: har login ko user ke PURANE logins se compare karo."""
import pandas as pd

FEATURES = ["new_country", "new_device", "new_ip", "recent_fails", "night"]

def add_features(df):
    df = df.copy()
    df["time"] = pd.to_datetime(df["Login Timestamp"])
    df = df.sort_values(["User ID", "time"])
    df["device"] = (df["Device Type"].astype(str) + "|" + df["OS Name and Version"].astype(str)
                    + "|" + df["Browser Name and Version"].astype(str))
    users = df.groupby("User ID")
    df["history"] = users.cumcount()
    for col, name in [("Country", "new_country"), ("device", "new_device"), ("IP Address", "new_ip")]:
        first_time = ~df.duplicated(["User ID", col])
        df[name] = (first_time & (df["history"] > 0)).astype(int)
    df["fail"] = (~df["Login Successful"].astype(bool)).astype(int)
    df["recent_fails"] = users["fail"].transform(
        lambda s: s.shift().rolling(5, min_periods=1).sum()).fillna(0)
    df["night"] = (df["time"].dt.hour < 6).astype(int)  # UTC time
    return df

if __name__ == "__main__":
    out = add_features(pd.read_csv("data/processed/sample.csv"))
    out.to_csv("data/processed/features.csv", index=False)
    print(out[FEATURES].describe())
