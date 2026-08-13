from model.decision_engine import evaluate_decision


result = evaluate_decision(
    npv=10,
    roi=0.22,
    hurdle_rate=0.15,
    breakeven_month=18
)


print(result)