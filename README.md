# Heart Disease Prediction Project (MySQL + Python + Power BI)

This project implements the pipeline:

**CSV -> MySQL -> Python ML -> MySQL / CSV outputs -> Power BI**

It is built around the uploaded `heart.csv` dataset and is suitable for an academic DWM / ML mini-project.

## Folder Structure

- `data/heart.csv` - source dataset
- `sql/01_create_database.sql` - database and table creation
- `sql/02_load_data.sql` - MySQL import instructions
- `sql/03_views_for_powerbi.sql` - SQL views for Power BI
- `src/train_model.py` - trains models and exports predictions + metrics
- `src/load_predictions_to_mysql.py` - pushes prediction output into MySQL
- `src/test_mysql_connection.py` - validates DB connectivity
- `requirements.txt` - Python dependencies
- `docs/POWERBI_SETUP.md` - Power BI connection + dashboard guide
- `docs/MYSQL_WORKBENCH_SETUP.md` - connection guide
- `outputs/` - generated metrics and dashboard-ready files

## 1) Install Python packages

```bash
pip install -r requirements.txt
```

## 2) Create the MySQL database and table

Open MySQL Workbench and run:

1. `sql/01_create_database.sql`
2. `sql/02_load_data.sql`

## 3) Update database credentials

In the terminal, set these environment variables before running Python scripts.

### Windows PowerShell
```powershell
$env:MYSQL_HOST="localhost"
$env:MYSQL_PORT="3306"
$env:MYSQL_USER="root"
$env:MYSQL_PASSWORD="YOUR_PASSWORD"
$env:MYSQL_DATABASE="heart_disease_dw"
```

### CMD
```cmd
set MYSQL_HOST=localhost
set MYSQL_PORT=3306
set MYSQL_USER=root
set MYSQL_PASSWORD=YOUR_PASSWORD
set MYSQL_DATABASE=heart_disease_dw
```

## 4) Test MySQL connection

```bash
python src/test_mysql_connection.py
```

## 5) Train the model and export outputs

```bash
python src/train_model.py
```

This generates:
- `outputs/model_comparison.csv`
- `outputs/feature_importance.csv`
- `outputs/predictions.csv`
- `outputs/confusion_matrix.csv`
- `outputs/roc_curve_points.csv`
- `outputs/metrics.json`

## 6) Load predictions back into MySQL

```bash
python src/load_predictions_to_mysql.py
```

Then run:
- `sql/03_views_for_powerbi.sql`

## 7) Connect Power BI to MySQL

Use the steps in `docs/POWERBI_SETUP.md`.

## 8) Launch the Web Frontend

The project includes a professional web interface for real-time heart disease prediction:

```bash
python src/app.py
```

Then open your browser to `http://127.0.0.1:5000`

The web app allows users to:
- Input patient data through an intuitive form
- Get instant risk predictions with confidence scores
- View professional medical-style interface

---

## Recommended Dashboard Pages

### Page 1 - Executive Overview
- Total patients
- Predicted high-risk count
- Actual disease count
- Model accuracy

### Page 2 - Risk Analysis
- Disease count by age group
- Disease count by sex
- Disease count by chest pain type
- Average cholesterol by target

### Page 3 - Model Performance
- Confusion matrix
- ROC curve
- Precision / Recall / F1 cards
- Feature importance bar chart

### Page 4 - Prediction Explorer
- Table: all patients with actual vs predicted vs probability
- Filters: sex, cp, exang, thal, target

## Notes
- Power BI is for analytics and reporting, not proper model training.
- MySQL Workbench is for storage and querying, not ML.
- Python is the correct training layer for this project.
