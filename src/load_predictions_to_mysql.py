import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

BASE_DIR = Path(__file__).resolve().parents[1]
PREDICTIONS_PATH = BASE_DIR / "outputs" / "predictions.csv"

def get_engine():
    host = os.getenv("MYSQL_HOST", "localhost")
    port = os.getenv("MYSQL_PORT", "3306")
    user = os.getenv("MYSQL_USER", "root")
    password = os.getenv("MYSQL_PASSWORD", "")
    database = os.getenv("MYSQL_DATABASE", "heart_disease_dw")
    url = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
    return create_engine(url)

def main():
    if not PREDICTIONS_PATH.exists():
        raise FileNotFoundError("Run train_model.py first. predictions.csv not found.")

    df = pd.read_csv(PREDICTIONS_PATH)

    # source_row_number maps to CSV row order; patient_id maps because table is loaded in same order with AUTO_INCREMENT
    mysql_df = pd.DataFrame({
        "source_patient_id": df["source_row_number"],
        "actual_target": df["actual_target"],
        "predicted_target": df["predicted_target"],
        "prediction_probability": df["prediction_probability"],
        "split_type": df["split_type"],
        "model_name": df["model_name"]
    })

    engine = get_engine()
    with engine.begin() as conn:
        conn.execute(text("DELETE FROM model_predictions"))
        mysql_df.to_sql("model_predictions", con=conn, if_exists="append", index=False)
    print("Predictions loaded into MySQL table: model_predictions")

if __name__ == "__main__":
    main()
