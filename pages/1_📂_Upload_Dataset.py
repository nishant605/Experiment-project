import streamlit as st
import pandas as pd

st.title("📂 Upload Dataset")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    try:
        # Read the uploaded CSV file
        df = pd.read_csv(uploaded_file)

        st.session_state['df'] = df  # Store the DataFrame in session state

        st.success("Dataset uploaded successfully!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Rows", df.shape[0])
        col2.metric("Columns", df.shape[1])
        col3.metric("Memory (MB)", round(df.memory_usage().sum()/1024**2,2))

        st.subheader("Preview of the Dataset")
        st.dataframe(df.head())
    except Exception as e:
        st.error(f"Error reading the CSV file: {e}")
else:
    st.info("Please upload a CSV file to proceed.")