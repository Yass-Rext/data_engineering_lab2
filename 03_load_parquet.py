import duckdb
# The same extraction query from Part 2
transform_query = """
    SELECT
    id,
    name,
    email,
    address.city AS city,
    company.name AS company_name
    FROM read_json_auto('raw_data/raw_users.json')
"""

# The COPY command wraps our query and exports it to a Parquet file
export_query = f"""COPY ({transform_query}) TO 'clean_data/clean_users.parquet' (FORMAT PARQUET);
"""

print("⚙️ Transforming JSON and converting to Parquet...")
duckdb.sql(export_query)
print("✅ Successfully saved to clean_data/clean_users.parquet!")