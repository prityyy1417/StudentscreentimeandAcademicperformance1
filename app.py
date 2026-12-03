import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Student Analytics Dashboard", layout="wide")

st.title("🎓 Student Screen Time & Academic Performance Dashboard")
st.markdown("An interactive web app analyzing how sleep, screen time, and study habits relate to CGPA.")

# Load cleaned data
@st.cache_data
def load_data():
    # Reading directly from your exported CSV
    return pd.read_csv("/content/drive/MyDrive/Student screen time and academic performance/outputs/cleaned_student_screen_time_dataset.csv")

try:
    df_clean = load_data()
except Exception as e:
    st.error(f"Error loading dataset: {e}. Please make sure you have run the data cleaning cells and saved the cleaned CSV in your Drive.")
    st.stop()

# Sidebar Controls
st.sidebar.header("Dashboard Controls")
group_by = st.sidebar.selectbox(
    "Group By (Categorical Filter)",
    options=["gender", "year_of_study", "major_category", "residence_type", "chronotype", "primary_device"]
)

metric = st.sidebar.selectbox(
    "Numeric Metric to Analyze",
    options=["daily_screen_time_hours", "avg_sleep_hours_weekday", "sleep_quality_score", "weekly_study_hours", "class_attendance_percent", "cgpa"]
)

# Layout columns
col1, col2 = st.columns(2)

with col1:
    st.subheader(f"{metric.replace('_', ' ').title()} Distributions")
    fig_box = px.box(
        df_clean,
        x=group_by,
        y=metric,
        color=group_by,
        title=f"{metric} by {group_by}",
        template="plotly_white"
    )
    st.plotly_chart(fig_box, use_container_width=True)

with col2:
    st.subheader("Screen Time vs CGPA Analysis")
    fig_scatter = px.scatter(
        df_clean,
        x="daily_screen_time_hours",
        y="cgpa",
        color=group_by,
        trendline="ols",
        title="Daily Screen Time vs CGPA",
        template="plotly_white"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

# Data table option
if st.checkbox("Show Cleaned Raw Dataset"):
    st.dataframe(df_clean)
