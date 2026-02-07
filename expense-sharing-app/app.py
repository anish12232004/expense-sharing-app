import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Expense Sharing (GPay Style)",
    page_icon="💸",
    layout="centered"
)

# ---------------- TITLE ----------------
st.markdown(
    "<h1 style='text-align:center;'>💸 Expense Settlement Summary</h1>",
    unsafe_allow_html=True
)

st.markdown("---")

# ---------------- FINAL BALANCES ----------------
# (Taken from your calculation logic)
balances = {
    "A": 400,
    "B": -3900,
    "C": 6000,
    "D": -3200,
    "E": 700
}

# ---------------- SETTLEMENT LOGIC ----------------
payers = []
receivers = []

for user, bal in balances.items():
    if bal < 0:
        payers.append([user, abs(bal)])
    elif bal > 0:
        receivers.append([user, bal])

settlements = []

i = j = 0
while i < len(payers) and j < len(receivers):
    payer, pay_amt = payers[i]
    receiver, recv_amt = receivers[j]

    amount = min(pay_amt, recv_amt)

    settlements.append({
        "From": payer,
        "To": receiver,
        "Amount (₹)": amount
    })

    payers[i][1] -= amount
    receivers[j][1] -= amount

    if payers[i][1] == 0:
        i += 1
    if receivers[j][1] == 0:
        j += 1

# ---------------- SUMMARY METRICS ----------------
st.markdown("### 📊 Overview")

col1, col2, col3 = st.columns(3)
col1.metric("👥 Members", len(balances))
col2.metric("💸 Payers", len(payers))
col3.metric("💰 Receivers", len(receivers))

st.markdown("---")

# ---------------- TABLE VIEW ----------------
st.markdown("### 📋 Settlement Table")

df = pd.DataFrame(settlements)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

# ---------------- CARD VIEW (GPay Style) ----------------
st.markdown("### 🧾 Who Pays Whom")

for row in settlements:
    st.markdown(
        f"""
        <div style="
            background-color:#1e1e1e;
            padding:16px;
            border-radius:14px;
            margin-bottom:12px;
            border-left:6px solid #00c853;
            box-shadow: 0 4px 10px rgba(0,0,0,0.3);
        ">
            <h4 style="color:white; margin:0;">
                💸 <b>{row['From']}</b> pays 
                <span style="color:#00e676;">₹{row['Amount (₹)']}</span> 
                to <b>{row['To']}</b>
            </h4>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")

# ---------------- FOOTER ----------------
st.markdown(
    "<p style='text-align:center; color:gray;'>Built with ❤️ using Streamlit</p>",
    unsafe_allow_html=True
)