USE heart_disease_dw;

-- Option A: Use Workbench table import wizard on data/heart.csv
-- Option B: Use LOAD DATA LOCAL INFILE (enable LOCAL INFILE in MySQL if needed)

LOAD DATA LOCAL INFILE '/mnt/data/heart_disease_mysql_powerbi_project/data/heart.csv'
INTO TABLE heart_data
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal, target);

SELECT COUNT(*) AS total_rows FROM heart_data;
SELECT * FROM heart_data LIMIT 10;
