# Task 3 – Measure Usage and Cost

## SWYNEX Technologies Internship

### Project Overview
This project focuses on measuring resource usage and estimating costs using Python. It processes input data containing component details, environment information, request counts, storage usage, and unit costs.

The project validates the input data, calculates estimated costs, and generates summary reports to understand resource consumption.

### Objectives
- Validate the input dataset.
- Identify missing or invalid values.
- Measure total requests and storage usage.
- Calculate estimated resource costs.
- Generate summary reports.
- Perform validation testing for different input conditions.

### Technologies Used
- Python
- Pandas
- CSV
- JSON
- Matplotlib

### Project Structure

```text
Task3_Measure_Usage_and_Cost/
│
├── original_practice_data.csv
├── mock-input.json
├── data_dictionary.csv
├── validation-template-original.csv
│
├── measure_usage_cost.py
│
├── usage_cost_output.csv
├── usage_cost_detail.csv
├── usage_cost_summary.csv
├── usage_cost_summary.json
├── cost_by_component.csv
├── cost_by_environment.csv
├── cost_by_component.png
│
├── validation-results.csv
├── validation-template-completed.csv
├── validation_log.txt
│
└── task3_report.docx
```

### Execution Steps

**1. Install the required library**

```bash
py -m pip install pandas matplotlib
```

**2. Run the Python program**

```bash
py measure_usage_cost.py
```

### Validation Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input (24 records) | PASS |
| T02 | Empty input | PASS |
| T03 | Negative unit cost | PASS |

**Overall Result: 3/3 Tests Passed**

### Usage and Cost Summary

| Metric | Result |
|---|---:|
| Total Records | 24 |
| Total Requests | 111,757 |
| Total Storage | 164 GB |
| Estimated Total Cost | 4,409 |
| Average Estimated Cost | 183.71 |

### Cost Calculation

The project uses the following assumption:

`Estimated Cost = Storage (GB) × Unit Cost`

**Note:** The currency and billing period are not specified in the provided dataset. Therefore, the calculated values are estimates and not an actual cloud billing amount.

### Key Outcomes
- Successfully processed 24 records.
- Validated normal, empty, and invalid input scenarios.
- Calculated total requests and storage usage.
- Generated cost summaries by component and environment.
- Created CSV, JSON, and graphical reports.

### Conclusion
Task 3 successfully demonstrates how Python can be used to validate resource usage data, calculate estimated costs, and generate meaningful reports. All three validation test cases passed successfully.

### Internship
**Organization:** SWYNEX Technologies  
**Task:** Task 3 – Measure Usage and Cost  
**Domain:** Cloud Computing

