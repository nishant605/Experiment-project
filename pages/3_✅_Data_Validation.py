import streamlit as st
import pandas as pd

st.title("✅ Data Validation")

if "df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["df"]

st.header("Data Quality Checks")

missing_values = df.isnull().sum().sum()
duplicate_rows = df.duplicated().sum()

duplicate_user = 0
if 'user_id' in df.columns:
    duplicate_user = df["user_id"].duplicated().sum()

total_cells = df.shape[0] * df.shape[1]
missing_percentage = (missing_values / total_cells) * 100

col1, col2, col3 = st.columns(3)

col1.metric("Missing Values", missing_values)
col2.metric("Duplicate Rows", duplicate_rows)
col3.metric("Duplicate Users", duplicate_user)

st.subheader("validation Summary")

validation = pd.DataFrame({
    "Check": [
        "Missing Values",
        "Duplicate Rows",
        "Duplicate User IDs"
    ],
    "Value": [
        missing_values,
        duplicate_rows,
        duplicate_user
    ],
    "Status": [
        "✅ Pass" if missing_values == 0 else "❌ Fail",
        "✅ Pass" if duplicate_rows == 0 else "❌ Fail",
        "✅ Pass" if duplicate_user == 0 else "❌ Fail"
    ]
})

st.dataframe(validation, use_container_width=True)

score = 100

if missing_values > 0:
    score -= 30

if duplicate_rows > 0:
    score -= 35

if duplicate_user > 0:
    score -= 35

score = max(score, 0)

st.header("🏆 Data Quality Score")

st.progress(score / 100)

st.metric("Quality Score", f"{score}%")

if score == 100:
    st.success("Excellent! Dataset is ready for analysis.")
elif score >= 80:
    st.info("Good dataset with minor issues.")
elif score >= 60:
    st.warning("Dataset needs cleaning before analysis.")
else:
    st.error("Poor quality dataset. Cleaning is required.")