import streamlit as st

from services.ai_summary import generate_ai_summary

st.title("🤖 AI Experiment Insights")

if "experiment_metrics" not in st.session_state:
    st.warning("Run Statistical Analysis first.")
    st.stop()

metrics = st.session_state["experiment_metrics"]

if st.button("Generate AI Report"):

    with st.spinner("Generating insights..."):

        report = generate_ai_summary(metrics)

    st.markdown(report)