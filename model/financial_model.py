import numpy as np
import pandas as pd


def eased_ramp(month, ramp_months):
    """
    Creates a smooth S-shaped revenue ramp.
    """

    x = np.clip(month / ramp_months, 0, 1)

    return 3 * x**2 - 2 * x**3


def build_model(
    market_size,
    market_share,
    gross_margin,
    fixed_cost,
    ramp_months,
    hurdle_rate
):

    # -------------------------
    # 1. TIME PERIOD
    # -------------------------

    months = np.arange(0, 37)

    # -------------------------
    # 2. REVENUE
    # -------------------------

    full_scale_revenue = (
        market_size * market_share
    )

    revenue = []

    for month in months:

        if month == 0:
            revenue.append(0)

        else:
            ramp = eased_ramp(
                month,
                ramp_months
            )

            monthly_revenue = (
                full_scale_revenue / 12
            ) * ramp

            revenue.append(monthly_revenue)

    # -------------------------
    # 3. GROSS PROFIT
    # -------------------------

    revenue = np.array(revenue)

    gross_profit = (
        revenue * gross_margin
    )

    # -------------------------
    # 4. FIXED INVESTMENT
    # -------------------------

    fixed_investment = np.zeros(
        len(months)
    )

    # Initial investment happens at Month 0
    fixed_investment[0] = fixed_cost

    # -------------------------
    # 5. OPERATING CASH FLOW
    # -------------------------

    operating_cash_flow = (
        gross_profit - fixed_investment
    )

    # -------------------------
    # 6. CUMULATIVE CASH FLOW
    # -------------------------

    cumulative_cash_flow = np.cumsum(
        operating_cash_flow
    )

    # -------------------------
    # 7. DATAFRAME
    # -------------------------

    df = pd.DataFrame({
        "Month": months,
        "Revenue": revenue,
        "Gross Profit": gross_profit,
        "Fixed Investment": fixed_investment,
        "Operating Cash Flow": operating_cash_flow,
        "Cumulative Cash Flow": cumulative_cash_flow
    })

    # -------------------------
    # 8. YEAR 3 REVENUE
    # -------------------------

    year_3_revenue = df[
        (df["Month"] >= 25) &
        (df["Month"] <= 36)
    ]["Revenue"].sum()

    # -------------------------
    # 9. THREE-YEAR PROFIT
    # -------------------------

    three_year_profit = df[
        df["Month"] > 0
    ]["Operating Cash Flow"].sum() - fixed_cost

    # -------------------------
    # 10. BREAKEVEN
    # -------------------------

    breakeven = df[
        (df["Month"] > 0) &
        (df["Cumulative Cash Flow"] >= 0)
    ]

    if len(breakeven) > 0:

        breakeven_month = int(
            breakeven.iloc[0]["Month"]
        )

    else:

        breakeven_month = None

    # -------------------------
    # 11. ROI
    # -------------------------

    if fixed_cost > 0:

        roi = (
            three_year_profit /
            fixed_cost
        )

    else:

        roi = 0

    # -------------------------
    # 12. NPV
    # -------------------------

    monthly_discount_rate = (
        (1 + hurdle_rate) ** (1 / 12)
    ) - 1

    cash_flows = df[
        "Operating Cash Flow"
    ].values

    discount_factors = (
        1 + monthly_discount_rate
    ) ** months

    discounted_cash_flows = (
        cash_flows /
        discount_factors
    )

    npv = discounted_cash_flows.sum()

    # -------------------------
    # 13. RETURN RESULTS
    # -------------------------

    return {

        "data": df,

        "year_3_revenue":
            year_3_revenue,

        "three_year_profit":
            three_year_profit,

        "breakeven_month":
            breakeven_month,

        "roi":
            roi,

        "npv":
            npv
    }