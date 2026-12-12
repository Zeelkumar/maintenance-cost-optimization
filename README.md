# Maintenance Cost Optimization Using Monte Carlo Simulation

## Project Overview

A collaborative Prescriptive Analytics project evaluating
cooling fan replacement strategies for a data center
server rack containing three identical cooling fans.

The objective is to identify a cost-effective maintenance
policy while reducing downtime and technician visits.

## Maintenance Policies

- Current Policy: Replace only the failed fan or fans.
- Proposed Policy: Replace all three fans whenever one fails.

## Technologies

- Microsoft Excel
- Monte Carlo Simulation
- Probability Distributions
- Prescriptive Analytics
- Cost-Benefit Analysis

## Simulation Parameters

| Parameter | Value |
|---|---:|
| Cooling fans | 3 |
| Total fan replacements | 45 |
| Cost per fan | $32 |
| Labour cost per hour | $30 |
| Downtime cost per minute | $10 |
| Single fan replacement time | 20 minutes |
| Two fan replacement time | 30 minutes |
| Three fan replacement time | 40 minutes |

## Methodology

1. Define fan lifetime probability distributions.
2. Model technician arrival time uncertainty.
3. Generate random values using Monte Carlo simulation.
4. Simulate both maintenance policies.
5. Calculate hardware, labour and downtime costs.
6. Compare maintenance performance.
7. Recommend a cost-effective replacement strategy.

## Original Reported Results

| Metric | Current Policy | Proposed Policy |
|---|---:|---:|
| Hardware cost | $1,440 | $1,440 |
| Labour cost | $450 | $300 |
| Downtime cost | $20,500 | $9,700 |
| Total cost | $22,390 | $11,440 |
| Technician visits | 26 | 15 |

## Key Findings

- Reported cost savings: $10,950
- Reported cost reduction: 48.91%
- Technician visits reduced from 26 to 15.
- Downtime was the dominant cost component.

## Business Applications

- Predictive maintenance planning
- Data center operations
- Maintenance cost reduction
- Equipment reliability management
- Operational decision support

## Recommendation

The original simulation recommends replacing all three
fans together when one fails, under the modeled assumptions.

## Limitations

- Probability distributions are based on academic assumptions.
- Fan failures are assumed to be independent.
- Downtime cost is constant.
- The original Excel workbook is unavailable.
- Reported downtime minutes and downtime costs are inconsistent.
- Policies are compared over equal replacement counts,
  not equal operating lifetimes.
- Results require independent validation.

## Author

Zeelkumar Patel

Master's in Data Analytics
University of Niagara Falls Canada

Collaborative academic project.


## Python Monte Carlo Simulation Results

The original Excel simulation was reconstructed in Python
and evaluated across 1,000 Monte Carlo iterations.

| Metric | Current Policy | Proposed Policy |
|---|---:|---:|
| Average total cost | $24,455.50 | $12,814.75 |
| Hardware cost | $1,442.37 | $1,440.00 |
| Labour cost | $431.83 | $300.00 |
| Downtime cost | $22,581.30 | $11,074.75 |
| Technician visits | 41.29 | 15.00 |
| Downtime minutes | 2,258.13 | 1,107.47 |
| Operating hours | 19,862.80 | 17,072.90 |
| Cost per operating hour | $1.23 | $0.75 |

### Key Results

- Simulated average cost savings of $11,640.75.
- Total maintenance cost reduction of 47.60%.
- Reduced technician visits and equipment downtime.
- Lower maintenance cost per operating hour.

These results represent simulated outcomes rather than
actual business savings. The policies are compared over
approximately equal replacement counts.

## Interactive Dashboard

The Streamlit dashboard includes:

- Adjustable simulation parameters
- Interactive cost comparisons
- Operational performance analysis
- Monte Carlo cost distributions
- Policy recommendations
- Downloadable simulation results

## Run Locally

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Simulation Visualizations

### Total Cost Comparison
![Total Cost](images/total-cost-comparison.png)

### Maintenance Downtime
![Downtime](images/downtime-comparison.png)

### Technician Visits
![Technician Visits](images/technician-visits.png)

### Cost per Operating Hour
![Hourly Cost](images/cost-per-hour.png)

### Cost Breakdown
![Cost Breakdown](images/cost-breakdown.png)

### Monte Carlo Cost Distribution
![Cost Distribution](images/cost-distribution.png)


## Interactive Dashboard Preview

### Cost Analysis
![Cost Analysis](images/dashboard-cost-analysis.png)

### Operational Performance
![Operational Performance](images/dashboard-operational-performance.png)

### Simulation Distribution
![Simulation Distribution](images/dashboard-simulation-distribution.png)

### Recommendations
![Recommendations](images/dashboard-recommendations.png)

[![Streamlit](https://img.shields.io/badge/Streamlit-Live_Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://zeelkumar-maintenance-optimization.streamlit.app)

[Launch Interactive Dashboard](https://zeelkumar-maintenance-optimization.streamlit.app)

### Maintenance Cost Optimization

Interactive Monte Carlo simulation comparing cooling
fan replacement strategies and maintenance costs.

**Highlights:**
- 1,000 Monte Carlo simulation iterations
- 47.60% simulated total cost reduction
- $11,640.75 average simulated cost savings
- Interactive what-if scenario analysis
- Downloadable simulation results

**Tools:** Python, NumPy, Pandas, Streamlit, Plotly

[![GitHub](https://img.shields.io/badge/GitHub-View_Project-181717?style=for-the-badge&logo=github)](https://github.com/Zeelkumar/maintenance-cost-optimization)
[![Streamlit](https://img.shields.io/badge/Streamlit-Live_Dashboard-FF4B4B?style=for-the-badge&logo=streamlit)](https://zeelkumar-maintenance-optimization.streamlit.app)
