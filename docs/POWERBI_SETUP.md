# Power BI Setup

## 1. Connect Power BI to MySQL
1. Open Power BI Desktop
2. Home -> Get Data -> More -> Database -> MySQL database
3. Server: `localhost:3306`
4. Database: `heart_disease_dw`
5. Choose Import
6. Enter MySQL username and password

If Power BI asks for MySQL connector/driver, install **MySQL Connector/NET** or the required MySQL client components.

## 2. Select these tables/views
- `heart_data`
- `model_predictions`
- `vw_patient_risk_analysis`
- `vw_prediction_results`
- `vw_dashboard_summary`

## 3. Recommended visuals

### A. KPI Cards
- Total patients
- Actual disease cases
- Average cholesterol
- Average resting BP
- Accuracy / Recall / ROC-AUC (from `metrics.json` or a manually entered metrics table)

### B. Charts
- Clustered column chart: `age_group` vs count of `target`
- Donut chart: `sex` vs count of patients
- Bar chart: `cp` vs average `prediction_probability`
- Table: `source_patient_id`, `actual_target`, `predicted_target`, `prediction_probability`

### C. Confusion Matrix
Import `outputs/confusion_matrix.csv` as a separate CSV source in Power BI and show as matrix/table.

### D. ROC Curve
Import `outputs/roc_curve_points.csv` and use a line chart:
- X-axis: `fpr`
- Y-axis: `tpr`

### E. Feature Importance
Import `outputs/feature_importance.csv` and build a horizontal bar chart.

## 4. Suggested DAX Measures
```DAX
Actual Disease Rate = DIVIDE(SUM(heart_data[target]), COUNTROWS(heart_data))
Predicted Positive Rate = DIVIDE(SUM(model_predictions[predicted_target]), COUNTROWS(model_predictions))
Average Prediction Probability = AVERAGE(model_predictions[prediction_probability])
```

## 5. Final demo flow
1. Explain source dataset
2. Show MySQL schema and import
3. Show Python ML training outputs
4. Show predictions stored back in MySQL
5. Show Power BI dashboards
