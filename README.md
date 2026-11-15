# Buy-Side DCF & LBO Valuation Engine

![CI Workflow](https://github.com/stefan931025-sys/buy-side-dcf-lbo-engine/actions/workflows/ci.yml/badge.svg)
![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

Institutional 3-statement Discounted Cash Flow (DCF) valuation engine and Leveraged Buyout (LBO) sensitivity suite designed for buy-side fundamental equity research, private credit, and special situations analysis[span_5](start_span)[span_5](end_span)[span_6](start_span)[span_6](end_span).

## 🚀 Features & Financial Methodology

* **Dynamic WACC Calculation:** Computes Weighted Average Cost of Capital incorporating corporate tax shields, CAPM cost of equity, and target capital structure weights[span_7](start_span)[span_7](end_span)[span_8](start_span)[span_8](end_span).
* **5-Year Unlevered Free Cash Flow (FCFF) Projections:** Models operating cash flows, capital expenditures, working capital deltas, Gordon Growth terminal values, and enterprise-to-equity value bridges[span_9](start_span)[span_9](end_span)[span_10](start_span)[span_10](end_span).
* **LBO Debt Schedule & Returns Attribution:** Simulates mandatory amortization, cash sweeps, debt paydown, and sponsor IRR / MOIC sensitivity matrices across entry and exit multiples[span_11](start_span)[span_11](end_span)[span_12](start_span)[span_12](end_span).
* **Scenario Sensitivity:** Evaluates Bull, Base, and Bear operating cases alongside WACC vs. Terminal Growth sensitivity tables[span_13](start_span)[span_13](end_span)[span_14](start_span)[span_14](end_span).

---

## 📊 Mathematical Specifications

### 1. Weighted Average Cost of Capital (WACC)

$$\text{WACC} = \left(\frac{E}{V} \cdot R_e\right) + \left(\frac{D}{V} \cdot R_d \cdot (1 - T_c)\right)$$

### 2. Enterprise Value & Gordon Growth Terminal Value

$$\text{EV} = \sum_{t=1}^{5} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{FCFF}_5 (1 + g)}{(\text{WACC} - g)(1 + \text{WACC})^5}$$

### 3. Sponsor Internal Rate of Return (IRR)

$$\text{IRR} = \left(\frac{\text{Exit Equity}}{\text{Initial Sponsor Equity}}\right)^{\frac{1}{n}} - 1$$

---

## 📁 Repository Structure

```text
buy-side-dcf-lbo-engine/
├── .devcontainer/             # Devcontainer configuration for Codespaces[span_15](start_span)[span_15](end_span)[span_16](start_span)[span_16](end_span)
├── .github/
│   └── workflows/
│       └── ci.yml             # GitHub Actions automated test workflow[span_17](start_span)[span_17](end_span)[span_18](start_span)[span_18](end_span)
├── core/
│   └── financial_valuation_engine.py # DCF & LBO valuation modules[span_19](start_span)[span_19](end_span)[span_20](start_span)[span_20](end_span)
├── tests/
│   └── test_valuation_engine.py # Automated pytest suite[span_21](start_span)[span_21](end_span)[span_22](start_span)[span_22](end_span)
├── main.py                    # Main execution pipeline script[span_23](start_span)[span_23](end_span)[span_24](start_span)[span_24](end_span)
├── repo_auditor.py            # Static AST analysis governance tool[span_25](start_span)[span_25](end_span)[span_26](start_span)[span_26](end_span)
├── requirements.txt           # Python dependencies[span_27](start_span)[span_27](end_span)[span_28](start_span)[span_28](end_span)
└── README.md                  # System documentation[span_29](start_span)[span_29](end_span)[span_30](start_span)[span_30](end_span)
