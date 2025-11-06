import pandas as pd
import csv

def generate_sql_insert_script(csv_file_path, table_name="your_table_name"):
    """
    Generates SQL INSERT statements from a CSV file.

    Args:
        csv_file_path (str): The path to the input CSV file.
        table_name (str): The name of the table to insert data into.

    Returns:
        list: A list of SQL INSERT statements.
    """
    try:
        df = pd.read_csv(csv_file_path, encoding='utf-8')
    except UnicodeDecodeError:
        df = pd.read_csv(csv_file_path, encoding='cp949') # Try cp949 for Korean characters

    values_to_insert = []
    for index, row in df.iterrows():
        name = row['기관명']
        base_url = row['홈페이지']
        region_code = row['행정구역코드']

        # Sanitize string values for SQL
        name = str(name).replace("'", "''")
        base_url = str(base_url).replace("'", "''")
        region_code = str(region_code).replace("'", "''")

        values_to_insert.append(f"('{name}', '{base_url}', '{region_code}')")
    
    if values_to_insert:
        sql = f"INSERT INTO {table_name} (name, base_url, region_code) VALUES\n"
        sql += ",\n".join(values_to_insert)
        sql += " ON CONFLICT (name) DO NOTHING;"
        return [sql]
    return []

if __name__ == "__main__":
    csv_path = "/Users/jeonghyunheo/CascadeProjects/crawling/data/mvp/local_sites.csv"
    table = "local_sites" # You can change this to your actual table name
    
    print(f"Generating SQL INSERT statements for table: {table} from {csv_path}")
    insert_statements = generate_sql_insert_script(csv_path, table)

    output_file = "/Users/jeonghyunheo/CascadeProjects/crawling/data/mvp/insert_local_sites.sql"
    with open(output_file, "w", encoding="utf-8") as f:
        for statement in insert_statements:
            f.write(statement + "\n")
    
    print(f"SQL INSERT statements generated and saved to {output_file}")
    print("You can now execute this SQL file against your database.")
