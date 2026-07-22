import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("📊 Exploratory Data Analysis")

# Check if dataset is uploaded
if "df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["df"]

# -------------------------------
# Basic Information
# -------------------------------

st.header("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])
col3.metric("Memory (MB)", round(df.memory_usage().sum()/1024**2,2))

# -------------------------------
# Preview
# -------------------------------

st.subheader("Dataset Preview")

st.dataframe(df.head(), use_container_width=True)

# -------------------------------
# Data Types
# -------------------------------

st.subheader("Data Types")

dtype_df = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str)
})

st.dataframe(dtype_df, use_container_width=True)

# -------------------------------
# Missing Values
# -------------------------------

st.subheader("Missing Values")

missing = df.isnull().sum().reset_index()
missing.columns = ["Column", "Missing Values"]

st.dataframe(missing, use_container_width=True)

# -------------------------------
# Summary Statistics
# -------------------------------

st.subheader("Summary Statistics")

st.dataframe(df.describe(include="all"), use_container_width=True)

# -------------------------------
# Categorical Features
# -------------------------------

st.header("Categorical Features")

categorical_cols = df.select_dtypes(include="object").columns

for col in categorical_cols:

    st.subheader(col)

    st.dataframe(
        df[col].value_counts().reset_index(),
        use_container_width=True
    )

# -------------------------------
# Numerical Distribution
# -------------------------------

st.header("Numerical Features")

numeric_cols = df.select_dtypes(include="number").columns

selected_col = st.selectbox(
    "Select Numerical Column",
    numeric_cols
)

fig, ax = plt.subplots(figsize=(8,4))

sns.histplot(
    df[selected_col],
    bins=30,
    kde=True,
    ax=ax
)

st.pyplot(fig)

# -------------------------------
# Correlation Heatmap
# -------------------------------

if len(numeric_cols) > 1:

    st.header("Correlation Heatmap")

    fig, ax = plt.subplots(figsize=(7,5))

    sns.heatmap(
        df[numeric_cols].corr(),
        annot=True,
        cmap="coolwarm",
        ax=ax
    )

    st.pyplot(fig)