"""Step 4: risk kyun hai, simple bhasha mein."""
def reasons(row):
    checks = [
        (row["new_country"], "Is user ke liye naya country", 0.3),
        (row["new_device"], "Naya device ya browser", 0.2),
        (row["new_ip"], "Naya IP address", 0.1),
        (row["recent_fails"] >= 3, "Pichhle 5 mein 3+ failed logins", 0.2),
        (row["Is Attack IP"], "IP known attacker list mein hai", 0.4),
    ]
    found = [(text, weight) for hit, text, weight in checks if hit]
    return [t for t, _ in found], min(sum(w for _, w in found), 1.0)
