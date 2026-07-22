import streamlit as st
import pandas as pd
import numpy as np
from scipy.stats import norm
from statsmodels.stats.proportion import (proportions_ztest, confint_proportions_2indep, proportion_effectsize)
from statsmodels.stats.power import NormalIndPower

st.title("📊 Statistical Analysis")

if "df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["df"]

if "group_col" not in st.session_state:
    st.warning("Please configure the experiment on the Experiment Metrics page.")
    st.stop()

group_col = st.session_state["group_col"]
conversion_col = st.session_state["conversion_col"]

mapping = {
    True: 1,
    False: 0,
    "True": 1,
    "False": 0,
    "TRUE": 1,
    "FALSE": 0,
    "Yes": 1,
    "No": 0,
    "yes": 1,
    "no": 0,
    1: 1,
    0: 0
}

df = df.copy()

df[conversion_col] = df[conversion_col].replace(mapping)

# Convert to numeric
df[conversion_col] = pd.to_numeric(
    df[conversion_col],
    errors="coerce"
)

control_group = st.session_state["control_group"]
treatment_group = st.session_state["treatment_group"]

control = df[df[group_col]==control_group]
treatment = df[df[group_col]==treatment_group]

sucess = np.array([control[conversion_col].sum(), treatment[conversion_col].sum()])
sample = np.array([len(control), len(treatment)])

control_rate = sucess[0] / sample[0]
treatment_rate = sucess[1] / sample[1]

st.header("📌 Hypothesis")

st.markdown("""
### Null Hypothesis (H₀)

The conversion rates of the two groups are equal.

### Alternative Hypothesis (H₁)

The conversion rates of the two groups are different.
""")

z_stat, p_value = proportions_ztest(sucess, sample)

ci_low, ci_high = confint_proportions_2indep(sucess[1], sample[1], sucess[0], sample[0], method='wald')

effect = proportion_effectsize(treatment_rate, control_rate)

analysis = NormalIndPower()
power = analysis.power(effect_size=effect, nobs1=sample[0], alpha=0.05, ratio=sample[1]/sample[0])

st.header("📈 Statistical Results")

c1, c2, c3 = st.columns(3)

c1.metric("Z Statistic", f"{z_stat:.3f}")
c2.metric("P-value", f"{p_value:.6g}")
c3.metric("Power", f"{power:.3f}")

c4, c5, c6 = st.columns(3)

c4.metric("Control Rate", f"{control_rate*100:.2f}%")
c5.metric("Treatment Rate", f"{treatment_rate*100:.2f}%")
c6.metric("Effect Size", f"{effect:.3f}")

st.header("95% Confidence Interval")

st.write(f"Lower Bound : **{ci_low:.6f}**")
st.write(f"Upper Bound : **{ci_high:.6f}**")

st.header("Decision")

alpha = 0.05

if p_value < alpha:

    st.success("✅ Reject the Null Hypothesis")

    st.success("The treatment has a statistically significant impact on conversion.")

else:

    st.error("❌ Fail to Reject the Null Hypothesis")

    st.info("No statistically significant difference was detected.")

    st.header("💼 Business Recommendation")


lift = ((treatment_rate - control_rate) / control_rate) * 100

if p_value < alpha and treatment_rate > control_rate:

    st.success(f"""
### Recommendation

Deploy **{treatment_group}**

**Reasons**

- Higher conversion rate
- Statistically significant result
- Positive confidence interval
- Relative Lift = {lift:.2f}%
- Statistical Power = {power:.2f}
""")

elif p_value < alpha:

    st.warning(f"""
The result is statistically significant, but **{control_group}** performs better than **{treatment_group}**.
Consider keeping the current version.
""")

else:

    st.warning("""
The experiment is inconclusive.

Collect more data or redesign the experiment before making a rollout decision.
""")

st.session_state["experiment_metrics"] = {
    "control_rate": control_rate * 100,
    "treatment_rate": treatment_rate * 100,
    "lift": lift,
    "z": z_stat,
    "p": p_value,
    "ci_low": ci_low,
    "ci_high": ci_high,
    "power": power,
    "effect": effect,
}