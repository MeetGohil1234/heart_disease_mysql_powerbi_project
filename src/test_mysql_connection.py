import os
from sqlalchemy import create_engine, text

def get_engine():
    host = os.getenv("MYSQL_HOST", "localhost")
    port = os.getenv("MYSQL_PORT", "3306")
    user = os.getenv("MYSQL_USER", "root")
    password = os.getenv("MYSQL_PASSWORD", "")
    database = os.getenv("MYSQL_DATABASE", "heart_disease_dw")
    url = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
    return create_engine(url)

if __name__ == "__main__":
    engine = get_engine()
    with engine.connect() as conn:
        result = conn.execute(text("SELECT DATABASE() AS db_name, COUNT(*) AS total_rows FROM heart_data"))
        row = result.mappings().first()
        print("Connected successfully")
        print(f"Database: {row['db_name']}")
        print(f"Rows in heart_data: {row['total_rows']}")
