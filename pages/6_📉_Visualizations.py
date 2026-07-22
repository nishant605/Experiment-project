import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📉 Experiment Visualizations")


if "df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["df"].copy()

st.sidebar.header("Visualization Settings")

group_col = st.session_state["group_col"]

conversion_candidates = []

conversion_col = st.session_state["conversion_col"]

mapping = {
    True:1,
    False:0,
    "True":1,
    "False":0,
    "Yes":1,
    "No":0,
    "yes":1,
    "no":0
}

df[conversion_col] = df[conversion_col].replace(mapping)

summary = df.groupby(group_col)[conversion_col].agg(Users="count",
          Conversions="sum",
          Conversion_Rate="mean"
      ).reset_index()

summary["Conversion_Rate"] = summary["Conversion_Rate"] * 100

st.header("📊 Conversion Rate by Group")

fig = px.bar(
    summary,
    x=group_col,
    y="Conversion_Rate",
    color=group_col,
    text=summary["Conversion_Rate"].round(2)
)

fig.update_traces(texttemplate="%{text:.2f}%")
fig.update_layout(yaxis_title="Conversion Rate (%)")

st.plotly_chart(fig, use_container_width=True)

st.header("📈 Total Conversions")

fig = px.bar(
    summary,
    x=group_col,
    y="Conversions",
    color=group_col,
    text="Conversions"
)

st.plotly_chart(fig, use_container_width=True)

numeric_cols = df.select_dtypes(include="number").columns.tolist()

if len(numeric_cols):

    st.header("📦 Distribution")

    selected = st.selectbox("Select Numerical Column",numeric_cols)

    fig = px.histogram(
        df,
        x=selected,
        nbins=30
    )

    st.plotly_chart(fig, use_container_width=True)

if len(numeric_cols) > 1:

    st.header("📊 Correlation Heatmap")

    corr = df[numeric_cols].corr()

    fig = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        aspect="auto"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.header("📥 Download Summary")

csv = summary.to_csv(index=False)

st.download_button(
    "Download Summary CSV",
    csv,
    file_name="experiment_summary.csv",
    mime="text/csv"
)