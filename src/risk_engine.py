"""Step 5: model score aur rules ko milakar final risk."""
import numpy as np
from explain import reasons
from features import FEATURES

def score(row, bundle):
    raw = -bundle["model"].score_samples(row[FEATURES].to_frame().T.astype(float))[0]
    anomaly = np.searchsorted(bundle["train_scores"], raw) / len(bundle["train_scores"])
    why, rules = reasons(row)
    total = 0.5 * anomaly + 0.5 * rules
    level = "High" if total >= 0.7 else "Medium" if total >= 0.4 else "Low"
    return round(float(total), 2), level, why
