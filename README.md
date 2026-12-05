# Discretionary Pairs Execution Desk

![Discretionary Pairs Execution Desk CI](https://github.com/stefan931025-sys/Discretionary-Pairs-Execution-Desk/actions/workflows/ci.yml/badge.svg)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![License MIT](https://img.shields.io/badge/License-MIT-green.svg)

A discretionary relative-value pairs execution and monitoring desk designed to evaluate cointegrated spread dislocations, manage leg sizing and risk limits, and support structured trade execution.

---

## Core Capabilities & Workflow

* **Spread & Dislocation Monitoring:** Tracks relative-value pair spreads, hedge ratios, and z-score deviations to surface high-conviction mean-reversion setups.
* **Execution & Position Sizing:** Translates discretionary desk signals into balanced multi-leg sizing and exposure controls.
* **Interactive Desk Interface (`core/dashboard.py`):** Provides visual spread diagnostics and risk oversight for active pair monitoring.
* **Automated Validation & Governance:** Includes `pytest` test coverage (`tests/test_pairs_execution.py`) and static AST auditing (`repo_auditor.py`).

---

## Mathematical Specifications

### 1. Pair Spread & Z-Score Divergence

$$S_t = P_{A,t} - \beta P_{B,t}$$

$$Z_t = \frac{S_t - \mu_S}{\sigma_S}$$

Where $\beta$ is the hedge ratio between leg $A$ and leg $B$, and $\mu_S$, $\sigma_S$ are the rolling mean and standard deviation of the spread.

---

## Repository Structure

```text
Discretionary-Pairs-Execution-Desk/
├── .devcontainer/               # Devcontainer configuration for Codespaces
├── .github/
│   └── workflows/
│       └── ci.yml               # GitHub Actions automated test workflow
├── core/
│   └── dashboard.py             # Desk analytics & visualization module
├── tests/
│   └── test_pairs_execution.py  # Automated pytest suite
├── .gitignore
├── LICENSE
├── main.py                      # Main execution pipeline script
├── README.md                    # System documentation
├── repo_auditor.py              # Static AST analysis governance tool
└── requirements.txt             # Python dependencies
