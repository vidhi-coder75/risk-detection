"""Step 6: dashboard. Chalao: streamlit run app.py"""
import sys
sys.path.append("src")
import joblib
import pandas as pd
import streamlit as st
from src.features import add_features
from src.risk_engine import score

@st.cache_data
def load():
    return pd.read_csv("data/processed/sample.csv")

df, bundle = load(), joblib.load("models/model.pkl")
st.title("Account Takeover Risk Detection")
user = st.selectbox("User ID", df["User ID"].unique()[:200])
past = df[df["User ID"] == user].sort_values("Login Timestamp")
st.subheader("Purane logins")
cols = ["Login Timestamp", "Country", "Device Type", "IP Address", "Login Successful"]
st.dataframe(past[cols].tail(10))

last = past.iloc[-1].copy()
st.subheader("Naya login test karo")
for col in ["Country", "Device Type", "IP Address"]:
    last[col] = st.text_input(col, str(last[col]))
last["Login Successful"] = st.checkbox("Password sahi tha", True)
last["Is Attack IP"] = st.checkbox("Attacker IP list mein hai", False)
last["Login Timestamp"] = str(pd.to_datetime(past["Login Timestamp"]).max() + pd.Timedelta(hours=1))

if st.button("Risk check karo"):
    row = add_features(pd.concat([past, last.to_frame().T], ignore_index=True)).iloc[-1]
    total, level, why = score(row, bundle)
    st.metric("Risk", level, f"score {total}", delta_color="off")
    for text in why or ["Koi suspicious sign nahi mila"]:
        st.write("- " + text)
