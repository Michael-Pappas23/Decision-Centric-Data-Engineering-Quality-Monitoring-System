from pathlib import Path
import pandas as pd
import streamlit as st

# --------------------------------------------------
# Paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent

executive_path = (
    PROJECT_ROOT
    / "outputs"
    / "executive_report.csv"
)

decision_path = (
    PROJECT_ROOT
    / "outputs"
    / "decision_report.csv"
)

history_path = (
    PROJECT_ROOT
    / "outputs"
    / "ddrs_history.csv"
)

# --------------------------------------------------
# Load Data
# --------------------------------------------------

executive_df = pd.read_csv(executive_path)
decision_df = pd.read_csv(decision_path)

history_df = None

if history_path.exists():
    history_df = pd.read_csv(history_path)

# --------------------------------------------------
# Extract Metrics
# --------------------------------------------------

completeness = executive_df.loc[
    executive_df["Metric"] == "Completeness",
    "Score"
].values[0]

accuracy = executive_df.loc[
    executive_df["Metric"] == "Accuracy",
    "Score"
].values[0]

consistency = executive_df.loc[
    executive_df["Metric"] == "Consistency",
    "Score"
].values[0]

timeliness = executive_df.loc[
    executive_df["Metric"] == "Timeliness",
    "Score"
].values[0]

ddrs = executive_df.loc[
    executive_df["Metric"] == "DDRS",
    "Score"
].values[0]

dcs = 100 - ddrs

# --------------------------------------------------
# Decision Statistics
# --------------------------------------------------

reorders = len(
    decision_df[
        decision_df["Decision"] == "REORDER NOW"
    ]
)

invalid_records = len(
    decision_df[
        decision_df["Decision"] == "INVALID DATA"
    ]
)

review_required = len(
    decision_df[
        decision_df["Decision"] == "REVIEW REQUIRED"
    ]
)

# --------------------------------------------------
# Dashboard
# --------------------------------------------------

st.set_page_config(
    page_title="Decision-Centric Dashboard",
    layout="wide"
)

st.title(
    "Decision-Centric Data Engineering Dashboard"
)

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "DDRS Risk Score",
    f"{ddrs:.2f}"
)

col2.metric(
    "Completeness",
    f"{completeness:.2f}%"
)

col3.metric(
    "Accuracy",
    f"{accuracy:.2f}%"
)

col4.metric(
    "Consistency",
    f"{consistency:.2f}%"
)

col5.metric(
    "Decision Confidence",
    f"{dcs:.2f}%"
)

# --------------------------------------------------
# DECISION SUMMARY
# --------------------------------------------------

st.subheader("Decision Summary")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Reorder Alerts",
    reorders
)

c2.metric(
    "Invalid Records",
    invalid_records
)

c3.metric(
    "Review Required",
    review_required
)

# --------------------------------------------------
# RISK STATUS
# --------------------------------------------------

st.subheader("Risk Status")

if ddrs < 20:
    st.success("LOW RISK")

elif ddrs < 40:
    st.warning("MEDIUM RISK")

else:
    st.error("HIGH RISK")

# --------------------------------------------------
# DDRS HISTORY
# --------------------------------------------------

if history_df is not None:

    st.subheader("DDRS Trend")

    history_df["Timestamp"] = pd.to_datetime(
        history_df["Timestamp"]
    )

    history_df = history_df.sort_values(
        "Timestamp"
    )

    st.line_chart(
        history_df.set_index(
            "Timestamp"
        )["DDRS"]
    )

# --------------------------------------------------
# EXECUTIVE REPORT
# --------------------------------------------------

st.subheader("Executive Report")

st.dataframe(
    executive_df,
    use_container_width=True
)

# --------------------------------------------------
# INVENTORY DECISIONS
# --------------------------------------------------

st.subheader("Inventory Decisions")

st.dataframe(
    decision_df,
    use_container_width=True
)