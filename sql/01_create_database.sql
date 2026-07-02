CREATE DATABASE IF NOT EXISTS heart_disease_dw;
USE heart_disease_dw;

DROP TABLE IF EXISTS heart_data;
CREATE TABLE heart_data (
    patient_id INT AUTO_INCREMENT PRIMARY KEY,
    age INT NOT NULL,
    sex TINYINT NOT NULL,
    cp TINYINT NOT NULL,
    trestbps INT NOT NULL,
    chol INT NOT NULL,
    fbs TINYINT NOT NULL,
    restecg TINYINT NOT NULL,
    thalach INT NOT NULL,
    exang TINYINT NOT NULL,
    oldpeak DECIMAL(4,2) NOT NULL,
    slope TINYINT NOT NULL,
    ca TINYINT NOT NULL,
    thal TINYINT NOT NULL,
    target TINYINT NOT NULL
);

DROP TABLE IF EXISTS model_predictions;
CREATE TABLE model_predictions (
    prediction_id INT AUTO_INCREMENT PRIMARY KEY,
    source_patient_id INT NOT NULL,
    actual_target TINYINT NOT NULL,
    predicted_target TINYINT NOT NULL,
    prediction_probability DECIMAL(8,6) NOT NULL,
    split_type VARCHAR(20) NOT NULL,
    model_name VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (source_patient_id) REFERENCES heart_data(patient_id)
);
