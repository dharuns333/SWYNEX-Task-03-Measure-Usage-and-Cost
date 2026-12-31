# Task 3 — Measure Usage and Cost

## Project
Demo web deployment (simulated) — usage and estimated cost analysis using the supplied fictional practice dataset.

## What this project measures
- Request volume (`requests`)
- Storage usage (`storage_gb`)
- Estimated cost per record
- Usage and estimated cost grouped by component and environment

## Important cost assumption
The supplied data dictionary identifies `unit_cost` only as a fictional unit-cost value. It does not specify a currency, billing period, or whether the unit cost applies to requests or storage. To make the exercise reproducible, this project explicitly assumes:

`estimated_cost = storage_gb × unit_cost`

The resulting totals are unitless estimates, not actual cloud bills. Do not interpret them as INR, USD, or provider pricing.

## Files
- `original_practice_data.csv` — unchanged supplied dataset.
- `usage_cost_output.csv` — full working output with estimated_cost.
- `usage_cost_detail.csv` — selected usage and cost fields.
- `usage_cost_summary.csv` — overall summary (created by the script).
- `cost_by_component.csv` — component-level aggregation.
- `cost_by_environment.csv` — environment-level aggregation.
- `usage_cost_summary.json` — summary and group aggregates.
- `measure_usage_cost.py` — reproducible calculation and validation script.
- `validation-results.csv` — three validation cases.
- `validation_log.txt` — expected and observed results.
- `cost_by_component.png` — cost comparison chart.
- `task3_report.docx` — report.

## Setup and run
Python 3.10+ and pandas are required.

```bash
py -m pip install pandas
py measure_usage_cost.py
```

## Validation
- T01 normal input: accepts the 24 supplied records and calculates output.
- T02 empty input: rejects an empty dataset.
- T03 constraint violation: rejects a negative unit_cost.

Run the script to reproduce the calculations and validation messages.

## Assumptions and limitations
- Component values are compute, storage, and network.
- Environment values are local and preview.
- Requests must be a non-negative whole number.
- Storage and unit cost must be non-negative numeric values.
- The cost formula is an explicit exercise assumption, not a provider billing formula.
- No currency, time period, cloud vendor, tax, discounts, or free-tier rules are supplied.
- This is analysis of simulated practice data, not live cloud usage or a real invoice.
