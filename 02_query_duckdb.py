import duckdb
# 1. We write a SQL query that targets the JSON file directly.
# Notice how DuckDB allows us to use dot notation (address.city) to extract nested JSON!
query = """
SELECT
    id,
    name,
    email,
    address.city AS city,
    company.name AS company_name
    FROM read_json_auto('raw_data/raw_users.json')
"""

print("🦆 Running DuckDB Query directly on the JSON file...\n")
# 2. Execute the query and display the results in the terminal
result = duckdb.sql(query)
result.show()