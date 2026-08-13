def evaluate_decision(
    npv,
    roi,
    hurdle_rate,
    breakeven_month
):

    # -------------------------
    # NPV TEST
    # -------------------------

    npv_pass = npv > 0

    # -------------------------
    # ROI TEST
    # -------------------------

    roi_pass = roi >= hurdle_rate

    # -------------------------
    # BREAKEVEN TEST
    # -------------------------

    if breakeven_month is not None:
        breakeven_pass = breakeven_month <= 24
    else:
        breakeven_pass = False

    # -------------------------
    # FINAL DECISION
    # -------------------------

    if (
        npv_pass
        and roi_pass
        and breakeven_pass
    ):

        decision = "ENTER"

        explanation = (
            "The opportunity creates positive economic value, "
            "meets the board's required return, and reaches "
            "breakeven within the acceptable 24-month window."
        )

        status = "positive"

    elif (
        npv_pass
        and roi_pass
    ):

        decision = "ENTER WITH CAUTION"

        explanation = (
            "The opportunity creates positive economic value "
            "and meets the board's required return, but the "
            "payback period indicates higher execution risk."
        )

        status = "warning"

    else:

        decision = "DO NOT ENTER"

        explanation = (
            "The opportunity does not currently generate "
            "sufficient economic value to meet the board's "
            "investment criteria."
        )

        status = "negative"

    return {
        "decision": decision,
        "explanation": explanation,
        "status": status,
        "npv_pass": npv_pass,
        "roi_pass": roi_pass,
        "breakeven_pass": breakeven_pass
    }