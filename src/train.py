"""Step 3: Isolation Forest train karo aur takeover cases par test karo."""
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from features import FEATURES
from risk_engine import score

df = pd.read_csv("data/processed/features.csv", parse_dates=["time"]).sort_values("time")
cut = int(len(df) * 0.7)  # purana 70% train, naya 30% test
train, test = df.iloc[:cut], df.iloc[cut:]
train = train[~train["Is Account Takeover"]]

model = IsolationForest(n_estimators=100, random_state=42).fit(train[FEATURES].astype(float))
bundle = {"model": model, "train_scores": np.sort(-model.score_samples(train[FEATURES].astype(float)))}
joblib.dump(bundle, "models/model.pkl")

attacks = test[test["Is Account Takeover"]]
normal = test[~test["Is Account Takeover"]]
normal = normal.sample(min(2000, len(normal)), random_state=42)
for name, data in [("Takeover", attacks), ("Normal", normal)]:
    if len(data) == 0:
        print(name, ": test data mein koi case nahi")
        continue
    flagged = sum(score(r, bundle)[1] != "Low" for _, r in data.iterrows())
    print(f"{name}: {flagged}/{len(data)} ko Medium ya High mila")
