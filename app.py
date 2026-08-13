import streamlit as st
import plotly.express as px

from model.financial_model import build_model
from model.sensitivity import calculate_sensitivity
from model.decision_engine import evaluate_decision


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Market Entry Decision Model",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("Market Entry Decision Model")

st.markdown(
    """
    ### NovaMart Retail

    **Decision question:** Should NovaMart enter the new
    market segment under the current financial assumptions?
    """
)


# --------------------------------------------------
# SIDEBAR — ASSUMPTIONS
# --------------------------------------------------

st.sidebar.header("Decision Assumptions")

st.sidebar.markdown(
    "Adjust the assumptions to see how the investment "
    "decision changes in real time."
)


market_size = st.sidebar.slider(
    "Market Size (₹ Cr)",
    min_value=50,
    max_value=500,
    value=250,
    step=10
)


market_share = st.sidebar.slider(
    "Expected Market Share (%)",
    min_value=1,
    max_value=20,
    value=8,
    step=1
) / 100


gross_margin = st.sidebar.slider(
    "Gross Margin (%)",
    min_value=10,
    max_value=60,
    value=32,
    step=1
) / 100


fixed_cost = st.sidebar.slider(
    "Initial Investment (₹ Cr)",
    min_value=1,
    max_value=50,
    value=15,
    step=1
)


ramp_months = st.sidebar.slider(
    "Ramp Period (Months)",
    min_value=6,
    max_value=36,
    value=18,
    step=1
)


hurdle_rate = st.sidebar.slider(
    "Board Hurdle Rate (%)",
    min_value=5,
    max_value=30,
    value=15,
    step=1
) / 100


# --------------------------------------------------
# RUN FINANCIAL MODEL
# --------------------------------------------------

results = build_model(
    market_size=market_size,
    market_share=market_share,
    gross_margin=gross_margin,
    fixed_cost=fixed_cost,
    ramp_months=ramp_months,
    hurdle_rate=hurdle_rate
)
# --------------------------------------------------
# DECISION ENGINE
# --------------------------------------------------

decision_result = evaluate_decision(
    npv=results["npv"],
    roi=results["roi"],
    hurdle_rate=hurdle_rate,
    breakeven_month=results["breakeven_month"]
)

# --------------------------------------------------
# KEY METRICS
# --------------------------------------------------

st.subheader("Investment Snapshot")


col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        label="Year-3 Revenue",
        value=f"₹{results['year_3_revenue']:.1f} Cr"
    )


with col2:

    if results["breakeven_month"] is not None:

        breakeven_text = (
            f"Month {results['breakeven_month']}"
        )

    else:

        breakeven_text = "Not reached"

    st.metric(
        label="Breakeven",
        value=breakeven_text
    )


with col3:

    st.metric(
        label="3-Year Net Profit",
        value=f"₹{results['three_year_profit']:.1f} Cr"
    )


with col4:

    st.metric(
        label="3-Year ROI",
        value=f"{results['roi'] * 100:.1f}%"
    )


# --------------------------------------------------
# NPV
# --------------------------------------------------

st.subheader("Investment Value")

npv_col1, npv_col2 = st.columns(2)


with npv_col1:

    st.metric(
        label="3-Year NPV",
        value=f"₹{results['npv']:.1f} Cr"
    )


with npv_col2:

    st.metric(
        label="Board Hurdle Rate",
        value=f"{hurdle_rate * 100:.1f}%"
    )


# --------------------------------------------------
# REVENUE TRAJECTORY
# --------------------------------------------------

st.subheader("Revenue Trajectory")

df = results["data"]


fig = px.line(
    df,
    x="Month",
    y="Revenue",
    markers=True,
    labels={
        "Month": "Month",
        "Revenue": "Monthly Revenue (₹ Cr)"
    },
    title="36-Month Revenue Ramp"
)


fig.update_layout(
    hovermode="x unified"
)


st.plotly_chart(
    fig,
    use_container_width=True
)
# --------------------------------------------------
# SENSITIVITY ANALYSIS
# --------------------------------------------------

st.subheader("What Actually Moves the Answer?")

st.markdown(
    """
    The chart below shows how much the project's NPV changes
    when each key assumption moves ±20% from the base case.
    """
)


sensitivity_df = calculate_sensitivity(
    market_size=market_size,
    market_share=market_share,
    gross_margin=gross_margin,
    fixed_cost=fixed_cost,
    ramp_months=ramp_months,
    hurdle_rate=hurdle_rate
)


fig_sensitivity = px.bar(
    sensitivity_df,
    x=["Low Impact", "High Impact"],
    y="Driver",
    orientation="h",
    barmode="overlay",
    labels={
        "value": "Change in NPV (₹ Cr)",
        "Driver": "Decision Driver"
    },
    title="NPV Sensitivity to Key Assumptions"
)


fig_sensitivity.update_layout(
    hovermode="closest"
)


st.plotly_chart(
    fig_sensitivity,
    use_container_width=True
)
# --------------------------------------------------
# INVESTMENT RECOMMENDATION
# --------------------------------------------------

st.subheader("Investment Recommendation")

decision = decision_result["decision"]
explanation = decision_result["explanation"]


if decision_result["status"] == "positive":

    st.success(
        f"### 🟢 {decision}\n\n"
        f"{explanation}"
    )

elif decision_result["status"] == "warning":

    st.warning(
        f"### 🟡 {decision}\n\n"
        f"{explanation}"
    )

else:

    st.error(
        f"### 🔴 {decision}\n\n"
        f"{explanation}"
    )


# --------------------------------------------------
# DECISION CRITERIA
# --------------------------------------------------

st.markdown("### Decision Criteria")

col1, col2, col3 = st.columns(3)


with col1:

    if decision_result["npv_pass"]:
        st.success("✓ Positive NPV")
    else:
        st.error("✗ Negative NPV")


with col2:

    if decision_result["roi_pass"]:
        st.success("✓ ROI meets hurdle")
    else:
        st.error("✗ ROI below hurdle")


with col3:

    if decision_result["breakeven_pass"]:
        st.success("✓ Breakeven ≤ 24 months")
    else:
        st.error("✗ Breakeven > 24 months")