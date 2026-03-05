import duckdb
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

import streamlit as st

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    layout="wide",
    page_title="Bank Analytics",
)

# Apply modern matplotlib style
plt.style.use("seaborn-v0_8")

st.title("Bank Analytics Dashboard")

# =====================================================
# DATABASE
# =====================================================

con = duckdb.connect("./bank_dateng/dev.duckdb")

# =====================================================
# KPI SECTION
# =====================================================

df_weekly = con.execute("SELECT * FROM transactions_last_seven_days_stats").fetchdf()

st.markdown("### Weekly Performance")

k1, k2, k3, k4, k5 = st.columns(5)

metrics = [
    ("Transactions", df_weekly.loc[0, "total_transactions_last_7_days"], ",.0f"),
    ("Volume", df_weekly.loc[0, "sum_abs_last_7_days"], ",.2f"),
    ("Avg Size", df_weekly.loc[0, "avg_abs_last_7_days"], ",.2f"),
    ("Deposits", df_weekly.loc[0, "deposit_count"], ",.0f"),
    ("Withdrawals", df_weekly.loc[0, "withdrawal_count"], ",.0f"),
]

for col, (label, value, fmt) in zip([k1, k2, k3, k4, k5], metrics):
    with col:
        st.metric(label, f"{value:{fmt}}")

st.divider()

# =====================================================
# BRANCH INSIGHTS
# =====================================================

st.markdown("### Branches and Accounts")

col_pie, col_hist, col_filters = st.columns([2, 2, 1])

# ---------------- Pie ----------------

with col_pie:
    st.markdown("**Proportion of Customers by Branch**")

    df_branch = con.execute(
        "SELECT branch_name, nr_customers FROM nr_customers_per_branch"
    ).fetchdf()

    fig, ax = plt.subplots(figsize=(7, 5))

    colors = plt.get_cmap("tab10").colors

    ax.pie(
        df_branch["nr_customers"],
        labels=df_branch["branch_name"],
        autopct="%1.1f%%",
        startangle=90,
        colors=colors[: len(df_branch)],
    )

    ax.axis("equal")
    st.pyplot(fig)

# ---------------- Filters ----------------

with col_filters:
    st.markdown("**Filters**")

    account_types = (
        con.execute("SELECT DISTINCT account_type FROM accounts")
        .fetchdf()["account_type"]
        .tolist()
    )

    selected_types = st.multiselect(
        "Account Type", account_types, default=account_types, key="account_type_filter"
    )

    branches = (
        con.execute("SELECT DISTINCT branch_id FROM accounts ORDER BY branch_id")
        .fetchdf()["branch_id"]
        .tolist()
    )

    selected_branches = st.multiselect(
        "Branch", branches, default=branches, key="branch_filter"
    )

# ---------------- Histogram ----------------

with col_hist:
    st.markdown("**Number of Accounts (filtered)**")

    if selected_types and selected_branches:
        query = """
        SELECT balance
        FROM accounts
        WHERE account_type IN (SELECT UNNEST(?))
        AND branch_id IN (SELECT UNNEST(?))
        """

        df_balance = con.execute(query, [selected_types, selected_branches]).fetchdf()

        fig2, ax2 = plt.subplots(figsize=(7, 5))

        ax2.hist(df_balance["balance"], bins=20)

        ax2.set_xlabel("Balance")
        ax2.set_ylabel("Frequency")

        ax2.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"{x:,.0f}"))

        st.pyplot(fig2)

st.divider()

# =====================================================
# TRANSACTION TRENDS
# =====================================================

st.markdown("### Transaction Trends")

left, right = st.columns([1, 3])

with left:
    min_date = con.execute("SELECT MIN(transaction_date) FROM transactions").fetchone()[
        0
    ]

    max_date = con.execute("SELECT MAX(transaction_date) FROM transactions").fetchone()[
        0
    ]

    start_date, end_date = st.date_input(
        "Date Range",
        (min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        key="date_filter",
    )

    transaction_type = st.radio(
        "Type", ["both", "deposit", "withdrawal"], key="type_filter"
    )

with right:
    query = """
    SELECT
        transaction_date,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_volume
    FROM transactions
    WHERE transaction_date BETWEEN ? AND ?
    """

    params = [start_date, end_date]

    if transaction_type != "both":
        query += " AND transaction_type = ?"
        params.append(transaction_type)

    query += """
    GROUP BY transaction_date
    ORDER BY transaction_date
    """

    df_time = con.execute(query, params).fetchdf()

    fig3, ax3 = plt.subplots(figsize=(10, 5))

    ax3.plot(
        df_time["transaction_date"],
        df_time["total_volume"],
        label="Volume",
        linewidth=2,
    )

    ax3.set_ylabel("Volume")
    ax3.set_xlabel("Date")
    ax3.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"{x:,.0f}"))

    ax4 = ax3.twinx()

    ax4.plot(
        df_time["transaction_date"],
        df_time["transaction_count"],
        label="Count",
        linestyle="--",
        linewidth=2,
        color="tab:gray",
    )

    ax4.set_ylabel("Count")
    ax4.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"{x:,.0f}"))

    lines = ax3.get_lines() + ax4.get_lines()
    labels = [line.get_label() for line in lines]
    ax3.legend(lines, labels, loc="upper left")

    st.pyplot(fig3)
