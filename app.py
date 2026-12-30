
import streamlit as st
import pandas as pd

from error_detector import detect_error

# Page configuration
st.set_page_config(
    page_title="LogWatch Dashboard",
    page_icon="💜",
    layout="wide"
)

# Custom CSS design
st.markdown("""
<style>

/* Main background */
.stApp {
    background: #F3EDFF;
}

/* Main title */
h1 {
    color: #7041A6 !important;
    font-weight: 800;
}

/* Section headings */
h2, h3 {
    color: #7041A6 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: white;
    padding: 25px;
    border-radius: 15px;
    border: 2px solid #DCCBFF;
    box-shadow: 0px 4px 12px rgba(112, 65, 166, 0.10);
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #7041A6 !important;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #7041A6 !important;
}

/* Buttons */
.stButton button {
    background-color: #7041A6;
    color: white;
    border-radius: 10px;
}

/* Table styling */
[data-testid="stTable"] {
    background-color: white;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# Dashboard heading
st.title("💜 LogWatch")
st.subheader("Real-Time Log Analysis & Error Detection System")

st.markdown("---")


# Read log file
file_path = "sample_logs/app.log"

with open(file_path, "r") as file:
    logs = file.readlines()


# Classify logs
log_data = []

for log in logs:
    log_type = detect_error(log)

    log_data.append({
        "Log Message": log.strip(),
        "Log Type": log_type
    })

df = pd.DataFrame(log_data)


# Calculate metrics
total_logs = len(df)
info_count = len(df[df["Log Type"] == "INFO"])
error_count = len(df[df["Log Type"] == "ERROR"])
warning_count = len(df[df["Log Type"] == "WARNING"])
critical_count = len(df[df["Log Type"] == "CRITICAL"])


# Dashboard metrics
st.subheader("📈 Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Logs", total_logs)
col2.metric("Errors", error_count)
col3.metric("Warnings", warning_count)
col4.metric("Critical", critical_count)

st.markdown("---")


# Log distribution chart
st.subheader("📊 Log Distribution")

chart_data = df["Log Type"].value_counts()

st.bar_chart(chart_data)

st.markdown("---")


# Log details and filter
st.subheader("📋 Log Details")

selected_level = st.selectbox(
    "Filter Logs by Level",
    ["All Logs", "INFO", "WARNING", "ERROR", "CRITICAL"]
)

if selected_level == "All Logs":
    filtered_df = df
else:
    filtered_df = df[df["Log Type"] == selected_level]

st.dataframe(filtered_df, use_container_width=True, hide_index=True)


# Completion message
st.success("Log analysis completed successfully!")

st.caption("LogWatch | Python • Streamlit • Pandas • Pytest")
