# Relative-Value Pairs Spread & Risk Framework

[![Pairs RV CI](https://img.shields.io/badge/CI-passing-brightgreen.svg)](https://github.com/stefan931025-sys/Discretionary-Pairs-Execution-Desk/actions)
[![Python 3.10](https://img.shields.io/badge/Python-3.10-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

A relative-value pairs research and risk-monitoring framework in Python for evaluating spread dislocations, hedge ratios, multi-leg position sizing, and exposure limits.

---

## Core Capabilities & Workflow

* **Spread & Dislocation Monitoring:** Tracks relative-value pair spreads, hedge ratios, and z-score deviations to surface mean-reversion candidates for research review.
* **Position Sizing & Risk Controls:** Translates spread signals into balanced multi-leg sizing alongside gross/net exposure limits and risk guardrails.
* **Interactive Analytics Interface (`core/dashboard.py`):** Provides visual spread diagnostics and risk oversight for active pair monitoring.
* **Automated Validation & Governance:** Includes `pytest` test coverage (`tests/test_pairs_execution.py`) and static AST auditing (`repo_auditor.py`).

---

## Mathematical Specifications

### 1. Pair Spread & Z-Score Divergence

$$S_t = P_{A,t} - \beta P_{B,t}$$

$$Z_t = \frac{S_t - \mu_t}{\sigma_t}$$

Where $\beta$ is the hedge ratio between leg $A$ and leg $B$, and $\mu_t, \sigma_t$ are the rolling mean and standard deviation of the spread.

---

## Repository Structure

```text
Discretionary-Pairs-Execution-Desk/
├── .devcontainer/                    # Devcontainer configuration for Codespaces
├── .github/
│   └── workflows/
│       └── ci.yml                    # GitHub Actions automated test workflow
├── core/
│   └── dashboard.py                  # Spread analytics & visualization module
├── tests/
│   └── test_pairs_execution.py       # Automated pytest suite
├── .gitignore
├── LICENSE
├── main.py                           # Main research pipeline script
├── README.md                         # Framework documentation
├── repo_auditor.py                   # Static AST analysis governance tool
└── requirements.txt                  # Python dependencies
