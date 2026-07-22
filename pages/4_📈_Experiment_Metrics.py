import streamlit as st
import pandas as pd

st.title("📈 Experiment Metrics")

if "df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["df"]

st.sidebar.header("⚙️ Experiment Configuration")

group_columns = [c for c in df.columns if df[c].dtype == 'object' or df[c].nunique() < 20]

if not group_columns:
    st.error("No suitable experiment group column found.")
    st.stop()

group_col = st.sidebar.selectbox("Select Experiment Group Column", group_columns)

conversion_candidates = []

for col in df.columns:
    unique = set(df[col].dropna().unique())
    if (
        unique.issubset({0,1}) or
        unique.issubset({True,False}) or
        unique.issubset({"Yes","No"}) or
        unique.issubset({"yes","no"}) or
        unique.issubset({"TRUE","FALSE"}) or
        unique.issubset({"True","False"})
    ):
        conversion_candidates.append(col)

if not conversion_candidates:
    conversion_candidates = list(df.columns)

conversion_col = st.sidebar.selectbox("Select Conversion Metric Column", conversion_candidates)

conversion_map = {True:1,
    False:0,
    "True":1,
    "False":0,
    "TRUE":1,
    "FALSE":0,
    "Yes":1,
    "No":0,
    "yes":1,
    "no":0}

df = df.copy()

df[conversion_col] = df[conversion_col].replace(conversion_map)

groups = sorted(df[group_col].dropna().unique())

if len(groups) < 2:
    st.error("Need at least two experiment groups.")
    st.stop()

control_group = st.sidebar.selectbox(
    "Control Group",
    groups
)

treatment_group = st.sidebar.selectbox(
    "Treatment Group",
    [g for g in groups if g != control_group]
)

st.session_state["group_col"] = group_col
st.session_state["conversion_col"] = conversion_col
st.session_state["control_group"] = control_group
st.session_state["treatment_group"] = treatment_group

grouped = (
    df.groupby(group_col)[conversion_col]
      .agg(["count","sum","mean"])
)

summary = grouped.reset_index()

summary.columns = ["Group","Users","Conversions","Conversion Rate"]

summary["Conversion Rate"] *= 100

total_users = len(df)
total_conversion = int(df[conversion_col].sum())
overall_rate = (total_conversion / total_users) * 100

st.header("Overall Metrics")

c1,c2,c3 = st.columns(3)

c1.metric("Total Users", f"{total_users:,}")
c2.metric("Conversions", f"{total_conversion:,}")
c3.metric("Overall Rate", f"{overall_rate:.2f}%")

st.header("Experiment Groups")

display = summary.copy()

display["Conversion Rate"] = display["Conversion Rate"].round(2)

st.dataframe(
    display,
    use_container_width=True
)

control = grouped.loc[control_group]
treatment = grouped.loc[treatment_group]

control_rate = control["mean"] * 100
treatment_rate = treatment["mean"] * 100

lift = (
    (treatment_rate-control_rate)
    / (control_rate or 1)
) * 100

st.header("Selected Comparison")

k1,k2,k3 = st.columns(3)

k1.metric(
    f"{control_group} Conversion",
    f"{control_rate:.2f}%"
)

k2.metric(
    f"{treatment_group} Conversion",
    f"{treatment_rate:.2f}%"
)

k3.metric(
    "Lift",
    f"{lift:.2f}%"
)

st.header("🏆 Result")

if treatment_rate > control_rate:

    st.success(
        f"""
✅ {treatment_group} performs better than {control_group}

Conversion Lift = {lift:.2f}%
"""
    )

elif treatment_rate < control_rate:

    st.error(
        f"""
❌ {control_group} performs better than {treatment_group}
"""
    )

else:

    st.info("Both groups perform equally.")


st.header("💡 Business Summary")

st.info(f"""
Experiment Group Column : **{group_col}**

Conversion Column : **{conversion_col}**

Control Group : **{control_group}**

Treatment Group : **{treatment_group}**

Control Conversion : **{control_rate:.2f}%**

Treatment Conversion : **{treatment_rate:.2f}%**

Relative Lift : **{lift:.2f}%**
""")