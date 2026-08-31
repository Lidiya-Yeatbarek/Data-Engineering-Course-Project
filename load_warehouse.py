import duckdb

con = duckdb.connect("/project/warehouse/weather.duckdb")

con.execute("""
    CREATE OR REPLACE TABLE weather AS
    SELECT *
   FROM read_csv_auto('/project/data/processed/weather.csv');
""")

result = con.execute("""
    SELECT COUNT(*) FROM weather;
""").fetchone()

print(f"Rows in warehouse: {result[0]}")

con.close()