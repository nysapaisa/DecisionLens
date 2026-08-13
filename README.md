# DecisionLens: A Market Entry Decision Model

An interactive decision-analytics case study designed to evaluate whether a mid-sized retailer should enter a new market segment.

The model combines financial forecasting, scenario assumptions, sensitivity analysis, and an explicit investment decision engine to translate business assumptions into an actionable recommendation.

## Business Question

> Should the retailer enter the new market segment?

Rather than presenting a static dashboard, DecisionLens allows a decision-maker to change key assumptions and immediately understand how those changes affect the investment case.

## Key Features

- Interactive market-entry assumptions
- 3-year financial projection
- Year-3 revenue estimation
- Breakeven analysis
- 3-year profit calculation
- ROI and NPV analysis
- Revenue ramp modelling
- NPV sensitivity analysis
- Explainable investment decision engine
- Real-time recommendation based on investment criteria

## Decision Framework

The model evaluates the opportunity using three primary criteria:

1. **Positive NPV**
2. **ROI ≥ Board Hurdle Rate**
3. **Breakeven within the acceptable payback period**

The resulting recommendation is:

- 🟢 **ENTER**
- 🟡 **ENTER WITH CAUTION**
- 🔴 **DO NOT ENTER**

## Model Structure

```text
Business Assumptions
        ↓
Financial Projection
        ↓
 ┌──────┴───────┐
 ↓              ↓
KPIs       Sensitivity Analysis
 │              │
 └──────┬───────┘
        ↓
  Decision Engine
        ↓
 Investment Recommendation
