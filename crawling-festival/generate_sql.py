

import csv

def generate_sql_from_csv(csv_file_path, sql_file_path):
    values = []
    with open(csv_file_path, 'r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        next(reader)  # Skip header row

        for row in reader:
            if len(row) >= 3 and row[2] == '존재':
                region_code = row[0]
                location_name = row[1]
                # Escape single quotes in location_name for SQL
                location_name = location_name.replace("'", "''")
                values.append(f"('{region_code}', '{location_name}')")

    if values:
        with open(sql_file_path, 'w', encoding='utf-8') as outfile:
            sql_insert = "INSERT INTO location_code (region_code, location_name) VALUES\n"
            sql_insert += ",\n".join(values)
            sql_insert += ";\n"
            outfile.write(sql_insert)

if __name__ == "__main__":
    csv_path = 'data/region_code.csv'
    sql_path = 'insert_location_codes.sql'
    generate_sql_from_csv(csv_path, sql_path)
    print(f"SQL insert statements generated successfully in {sql_path}")

