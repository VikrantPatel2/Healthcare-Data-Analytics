
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_DIR / "data" / "processed"

# --------------------------------------------------
# 2. DATABASE CONFIGURATION
# --------------------------------------------------

DB_CONFIG = {
    "username": "postgres",
    "password": "Vikrant123",
    "host": "localhost",
    "port": 5432,
    "database": "healthcare_analytics"
}

# Safely handles special characters in your password
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_CONFIG["username"],
    password=DB_CONFIG["password"],
    host=DB_CONFIG["host"],
    port=DB_CONFIG["port"],
    database=DB_CONFIG["database"]
)

engine = create_engine(connection_url)

# --------------------------------------------------
# 3. FIND CLEANED CSV FILES
# --------------------------------------------------

csv_files = sorted(DATA_DIR.glob("*_cleaned.csv"))

if not csv_files:
    raise FileNotFoundError(
        f"No cleaned CSV files found in: {DATA_DIR}"
    )

print("Files found:", len(csv_files))

# --------------------------------------------------
# 4. LOAD CSV FILES INTO POSTGRESQL
# --------------------------------------------------

for file_path in csv_files:

    table_name = file_path.stem.replace("_cleaned", "")

    print(f"\nLoading: {file_path.name}")

    df = pd.read_csv(file_path, low_memory=False)

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace(r"[^a-z0-9_]", "", regex=True)
    )

    # Load data into PostgreSQL
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=5000,
        method="multi"
    )

    print(f"Table created: {table_name}")
    print(f"Rows loaded: {len(df):,}")
    print(f"Columns: {len(df.columns)}")

# --------------------------------------------------
# 5. VERIFY DATABASE TABLES
# --------------------------------------------------

with engine.connect() as connection:

    result = connection.execute(text("""
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        AND table_type = 'BASE TABLE'
        ORDER BY table_name;
    """))

    print("\nTABLES IN POSTGRESQL")

    for row in result:
        print("-", row[0])

print("\nData loading completed.")
