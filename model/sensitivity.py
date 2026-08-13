import pandas as pd

from model.financial_model import build_model


def calculate_sensitivity(
    market_size,
    market_share,
    gross_margin,
    fixed_cost,
    ramp_months,
    hurdle_rate
):

    base_results = build_model(
        market_size,
        market_share,
        gross_margin,
        fixed_cost,
        ramp_months,
        hurdle_rate
    )

    base_npv = base_results["npv"]

    assumptions = {
        "Market Size": (
            market_size,
            market_size * 0.8,
            market_size * 1.2
        ),

        "Market Share": (
            market_share,
            market_share * 0.8,
            market_share * 1.2
        ),

        "Gross Margin": (
            gross_margin,
            gross_margin * 0.8,
            gross_margin * 1.2
        ),

        "Initial Investment": (
            fixed_cost,
            fixed_cost * 1.2,
            fixed_cost * 0.8
        ),

        "Ramp Period": (
            ramp_months,
            ramp_months * 1.2,
            ramp_months * 0.8
        ),

        "Hurdle Rate": (
            hurdle_rate,
            hurdle_rate * 1.2,
            hurdle_rate * 0.8
        )
    }

    results = []

    for name, values in assumptions.items():

        base, low, high = values

        # Start with base assumptions
        params_low = {
            "market_size": market_size,
            "market_share": market_share,
            "gross_margin": gross_margin,
            "fixed_cost": fixed_cost,
            "ramp_months": ramp_months,
            "hurdle_rate": hurdle_rate
        }

        params_high = params_low.copy()

        # Change only the selected variable
        if name == "Market Size":
            params_low["market_size"] = low
            params_high["market_size"] = high

        elif name == "Market Share":
            params_low["market_share"] = low
            params_high["market_share"] = high

        elif name == "Gross Margin":
            params_low["gross_margin"] = low
            params_high["gross_margin"] = high

        elif name == "Initial Investment":
            params_low["fixed_cost"] = low
            params_high["fixed_cost"] = high

        elif name == "Ramp Period":
            params_low["ramp_months"] = low
            params_high["ramp_months"] = high

        elif name == "Hurdle Rate":
            params_low["hurdle_rate"] = low
            params_high["hurdle_rate"] = high

        low_result = build_model(**params_low)
        high_result = build_model(**params_high)

        low_npv = low_result["npv"]
        high_npv = high_result["npv"]

        low_impact = low_npv - base_npv
        high_impact = high_npv - base_npv

        results.append({
            "Driver": name,
            "Low Impact": low_impact,
            "High Impact": high_impact,
            "Impact Range": abs(high_impact - low_impact)
        })

    sensitivity_df = pd.DataFrame(results)

    sensitivity_df = sensitivity_df.sort_values(
        "Impact Range",
        ascending=True
    )

    return sensitivity_df