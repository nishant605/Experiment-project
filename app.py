import streamlit as st

st.set_page_config(
    page_title="AI Experimentation Platform",
    page_icon="🧪",
    layout="wide"
)

st.title("🧪 AI Experimentation Platform")

st.markdown("""
Welcome to the **AI Experimentation Platform**.

This application helps you analyze A/B testing experiments by providing:

- 📂 CSV Upload
- 📊 Exploratory Data Analysis
- ✅ Data Validation
- 📈 Conversion Metrics
- 📉 Statistical Testing
- 📊 Interactive Visualizations
- 🤖 AI-generated Summary
- 💡 Business Recommendation

Use the sidebar to navigate through the application.
""")

st.success("Select a page from the sidebar to begin.")