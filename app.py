import streamlit as st

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Funded Challenge Tracker",
    page_icon="📊",
    layout="centered"
)

# -----------------------------
# HEADER
# -----------------------------
st.title("📊 Funded Challenge Tracker")

st.markdown(
    """
Track your funded account progress, drawdown limits,
and profit target in real-time.
"""
)

st.divider()

# -----------------------------
# INPUTS
# -----------------------------
st.subheader("Challenge Settings")

account_size = st.number_input(
    "Account Size ($)",
    min_value=1000.0,
    value=100000.0,
    step=1000.0
)

daily_dd_percent = st.number_input(
    "Daily Drawdown Limit (%)",
    min_value=1.0,
    value=5.0
)

max_dd_percent = st.number_input(
    "Maximum Drawdown Limit (%)",
    min_value=1.0,
    value=10.0
)

profit_target_percent = st.number_input(
    "Profit Target (%)",
    min_value=1.0,
    value=10.0
)

current_balance = st.number_input(
    "Current Balance ($)",
    min_value=0.0,
    value=100000.0
)

# -----------------------------
# CALCULATIONS
# -----------------------------
daily_dd_amount = account_size * (daily_dd_percent / 100)

max_dd_amount = account_size * (max_dd_percent / 100)

profit_target_amount = (
    account_size * profit_target_percent / 100
)

current_profit = (
    current_balance - account_size
)

remaining_profit = max(
    0,
    profit_target_amount - current_profit
)

progress = min(
    100,
    max(
        0,
        (
            current_profit /
            profit_target_amount
        ) * 100
    )
)

# -----------------------------
# RESULTS
# -----------------------------
st.divider()

st.subheader("Challenge Statistics")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Daily DD Limit",
        f"${daily_dd_amount:,.2f}"
    )

    st.metric(
        "Profit Needed",
        f"${remaining_profit:,.2f}"
    )

with col2:
    st.metric(
        "Max DD Limit",
        f"${max_dd_amount:,.2f}"
    )

    st.metric(
        "Progress",
        f"{progress:.2f}%"
    )

# -----------------------------
# PROGRESS BAR
# -----------------------------
st.divider()

st.subheader("Progress")

st.progress(progress / 100)

# -----------------------------
# STATUS
# -----------------------------
if progress >= 100:
    st.success(
        "🎉 Challenge Passed!"
    )

elif current_balance <= (
    account_size - max_dd_amount
):
    st.error(
        "❌ Maximum Drawdown Violated"
    )

else:
    st.warning(
        "⏳ Challenge In Progress"
    )

# -----------------------------
# ACCOUNT HEALTH
# -----------------------------
st.divider()

st.subheader("Account Health")

drawdown_floor = (
    account_size - max_dd_amount
)

st.info(
    f"""
Current Balance: ${current_balance:,.2f}

Profit Target: ${account_size + profit_target_amount:,.2f}

Maximum Drawdown Floor:
${drawdown_floor:,.2f}
"""
)

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")

st.caption(
    "Built with Python, Streamlit and Risk Management Principles"
)