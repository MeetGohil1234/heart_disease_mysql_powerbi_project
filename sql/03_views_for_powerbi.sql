USE heart_disease_dw;

CREATE OR REPLACE VIEW vw_patient_risk_analysis AS
SELECT
    hd.patient_id,
    hd.age,
    CASE
        WHEN hd.age < 40 THEN 'Under 40'
        WHEN hd.age BETWEEN 40 AND 49 THEN '40-49'
        WHEN hd.age BETWEEN 50 AND 59 THEN '50-59'
        WHEN hd.age BETWEEN 60 AND 69 THEN '60-69'
        ELSE '70+'
    END AS age_group,
    hd.sex,
    hd.cp,
    hd.trestbps,
    hd.chol,
    hd.fbs,
    hd.restecg,
    hd.thalach,
    hd.exang,
    hd.oldpeak,
    hd.slope,
    hd.ca,
    hd.thal,
    hd.target
FROM heart_data hd;

CREATE OR REPLACE VIEW vw_prediction_results AS
SELECT
    mp.prediction_id,
    mp.source_patient_id,
    hd.age,
    hd.sex,
    hd.cp,
    hd.chol,
    hd.thalach,
    hd.exang,
    hd.oldpeak,
    hd.ca,
    hd.thal,
    mp.actual_target,
    mp.predicted_target,
    mp.prediction_probability,
    mp.split_type,
    mp.model_name,
    mp.created_at
FROM model_predictions mp
JOIN heart_data hd
    ON mp.source_patient_id = hd.patient_id;

CREATE OR REPLACE VIEW vw_dashboard_summary AS
SELECT
    COUNT(*) AS total_patients,
    SUM(target) AS actual_disease_cases,
    ROUND(AVG(age), 2) AS avg_age,
    ROUND(AVG(chol), 2) AS avg_cholesterol,
    ROUND(AVG(trestbps), 2) AS avg_resting_bp,
    ROUND(AVG(thalach), 2) AS avg_max_heart_rate
FROM heart_data;
