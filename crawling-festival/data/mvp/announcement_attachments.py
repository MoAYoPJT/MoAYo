import json
import os
import csv
import requests
import boto3
import psycopg2
import psycopg2.extras
from datetime import datetime
import random

# --- 1. Configuration ---
# !!== Fill these in with your details ==!!
DB_CONFIG = {
    "host": "k13s301.p.ssafy.io",
    "port": 5432,
    "database": "karrot_app",
    "user": "karrot",
    "password": "karrot123"
}

S3_CONFIG = {
    "bucket_name": "karrot-informations",
    "region_name": "ap-northeast-2" # e.g., 'us-east-1'
}

JSON_FILE_PATH = "extracted_contents_with_content.json"
REGION_CODE_CSV_PATH = "../region_code.csv"
TEMP_DOWNLOAD_DIR = "data/downloads"

# --- 2. Helper Functions ---

def connect_db():
    """Establishes a connection to the PostgreSQL database."""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        print("Database connection established.")
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None

def connect_s3():
    """Establishes a connection to S3."""
    try:
        # Ensure your AWS credentials (KEY, SECRET) are set in your
        # environment, or use an IAM role.
        s3_client = boto3.client("s3",
            region_name=S3_CONFIG["region_name"],
            aws_access_key_id="AKIA4GE3ILT6YNQ6D3N5",
            aws_secret_access_key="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")
        
        print("S3 connection established.")
        return s3_client
    except Exception as e:
        print(f"Error connecting to S3: {e}")
        return None

def load_region_data(csv_path):
    """
    Loads a list of valid region names and a map from region name to region code.
    """
    region_name_to_code_map = {}
    try:
        # Use 'utf-8-sig' to handle the BOM (Byte Order Mark) at the start of the file
        with open(csv_path, mode='r', encoding='utf-8-sig') as infile:
            reader = csv.DictReader(infile)
            for row in reader:
                # We only want to load active administrative districts (폐지여부 == '존재')
                if row.get('법정동명') and row.get('법정동코드') and row.get('폐지여부') == '존재':
                    name = row['법정동명'].strip()
                    code = row['법정동코드'].strip()
                    region_name_to_code_map[name] = code
        
        region_names_list = sorted(list(region_name_to_code_map.keys()), key=len)
        print(f"Loaded {len(region_name_to_code_map)} active region mappings from {csv_path}.")
        return region_names_list, region_name_to_code_map
    except Exception as e:
        print(f"Error loading region data: {e}")
        return [], {}

def find_matching_region(office_name, valid_regions_list):
    """
    Finds a matching official region name from a list of valid regions.
    It cleans the office name by removing common suffixes and then searches.
    e.g., '대덕구청' -> '대덕구' -> finds '대전광역시 대덕구'
    """
    # 1. Direct match first for speed and accuracy
    if office_name in valid_regions_list:
        return office_name

    # 2. Heuristic match by cleaning the office name
    suffixes_to_remove = ['청', '보건소', '의회', '시설관리공단', '도시관리공단']
    clean_name = office_name.strip()

    for suffix in suffixes_to_remove:
        if clean_name.endswith(suffix):
            clean_name = clean_name[:-len(suffix)]
            break # Stop after removing the first found suffix

    # Find the first region name that contains the cleaned name
    for region in valid_regions_list:
        if clean_name in region:
            return region
    
    return None # No match found

def parse_date(date_str):
    """
    Parses the inconsistent 'date' field from the JSON.
    If parsing fails, returns the current datetime.
    """
    try:
        # Tries to parse format "2025. 10. 30."
        return datetime.strptime(date_str, "%Y. %m. %d.")
    except (ValueError, TypeError):
        # Catches errors from "문화체육과" or None values
        print(f"Warning: Could not parse date '{date_str}'. Defaulting to current time.")
        return datetime.now()

def get_or_create_site_id(cursor, office_name):
    """
    Finds the site_id for an office, creating a new site entry if needed.
    Assumes a 'site' table exists.
    """
    try:
        cursor.execute("SELECT id FROM source_sites WHERE name = %s", (office_name,))
        result = cursor.fetchone()
        if result:
            return result[0]
        else:
            # Not found, create it
            print(f"Not Found")
            return None
            # print(f"Creating new site entry for: {office_name}")
            # cursor.execute(
            #     "INSERT INTO source_sites (site_name) VALUES (%s) RETURNING site_id",
            #     (office_name,)
            # )
            # return cursor.fetchone()[0]
    except Exception as e:
        print(f"Error in get_or_create_site_id for '{office_name}': {e}")
        raise # Re-raise to stop the transaction

def get_file_type_from_name(file_name):
    """Gets the file extension to use as the file_type."""
    if not file_name:
        return None
    parts = os.path.splitext(file_name)
    if len(parts) == 2:
        return parts[1] # Returns ".pdf", ".hwpx", etc.
    return None

def download_file(url, target_dir):
    """
    Downloads a file from a URL to a local directory.
    Returns local_file_path or None.
    """
    try:
        if not os.path.exists(target_dir):
            os.makedirs(target_dir)
    except OSError as e:
        print(f"Error: Could not create download directory {target_dir}: {e}")
        return None

    try:
        with requests.get(url, stream=True, timeout=10) as r:
            r.raise_for_status()
            # Get original filename from URL
            local_filename = url.split('/')[-1]
            local_file_path = os.path.join(target_dir, local_filename)

            with open(local_file_path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)

            print(f"Downloaded {url} to {local_file_path}")
            return local_file_path
    except requests.exceptions.RequestException as e:
        print(f"Error downloading {url}: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred during download: {e}")
        return None

def upload_to_s3(s3_client, local_file_path, s3_key):
    """Uploads a local file to S3."""
    try:
        s3_client.upload_file(
            local_file_path,
            S3_CONFIG["bucket_name"],
            s3_key
        )
        # Construct the public S3 URL
        s3_public_url = f"https://{S3_CONFIG['bucket_name']}.s3.{S3_CONFIG['region_name']}.amazonaws.com/{s3_key}"
        print(f"Uploaded to {s3_public_url}")
        return s3_public_url # Return the public S3 URL
    except Exception as e:
        print(f"Error uploading {local_file_path} to S3: {e}")
        return None

# --- 3. Main Processing Function ---

def process_and_insert_data():
    """Main function to read JSON, process, and insert into DB and S3."""
    
    # Load JSON data
    try:
        with open(JSON_FILE_PATH, 'r', encoding='utf-8') as f:
            all_data = json.load(f)
        print(f"Loaded {len(all_data)} records from {JSON_FILE_PATH}")
    except Exception as e:
        print(f"Failed to read or parse JSON file: {e}")
        return

    # Load region names for matching and the name-to-code map
    valid_region_names_list, region_name_to_code_map = load_region_data(REGION_CODE_CSV_PATH)

    # Connect to services
    conn = connect_db()
    s3_client = connect_s3()

    if not conn or not s3_client:
        print("Failed to establish connections. Exiting.")
        return

    try:
        with conn: # Use 'with' for automatic commit/rollback
            with conn.cursor() as cur:
                
                for announcement in all_data:
                    # A. Skip failed extractions
                    if announcement.get('extraction_status') == 'failed':
                        print(f"Skipping failed extraction: {announcement.get('title')}")
                        continue
                    
                    # B. Get or create Site ID
                    office_name = announcement.get('office')
                    if not office_name:
                        print(f"Skipping - no 'office' field: {announcement.get('title')}")
                        continue
                    site_id = get_or_create_site_id(cur, office_name)

                    # Find a matching location using the new flexible logic
                    matched_location = find_matching_region(office_name, valid_region_names_list)

                    if matched_location and matched_location in region_name_to_code_map:
                        region_code = region_name_to_code_map[matched_location]
                        print(f"Mapped office '{office_name}' to location '{matched_location}' (Code: {region_code})")
                    else:
                        print(f"Skipping: No matching location found for '{office_name}' in region_code.csv.")
                        continue
                    
                    # C. Parse date (using the updated function)
                    posted_at = parse_date(announcement.get('date'))

                    # D. Insert into "공지/행사" (Announcement) table
                    sql_insert_announcement = """
                    INSERT INTO announcements (
                        crawling_site_id, origin_url, title, content_text, location, announcement_type, posted_at,
                        created_at, updated_at
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s,
                        CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
                    RETURNING id;
                    """
                    
                    announcement_type = random.choice(["NOTICE", "FESTIVAL"])
                    print(matched_location) # DEBUG
                    
                    cur.execute(sql_insert_announcement, (
                        site_id,
                        announcement.get('url'),
                        announcement.get('title'),
                        announcement.get('content'),
                        region_code, # Use the region_code for the foreign key
                        announcement_type,
                        posted_at
                    ))
                    
                    announcement_id = cur.fetchone()[0]
                    print(f"Inserted announcement ID: {announcement_id} for '{announcement.get('title')}'")

                    # E. Process Attachments
                    for att in announcement.get('attachments', []):
                        file_url = att.get('file_url')
                        file_name = att.get('file_name')
                        if not file_url or not file_name:
                            continue
                        
                        # 1. Download
                        local_path = download_file(file_url, TEMP_DOWNLOAD_DIR)
                        if not local_path:
                            print(f"Skipping attachment, download failed: {file_url}")
                            continue

                        # 2. Upload to S3
                        s3_key = f"announcements/{announcement_id}/{file_name}"
                        s3_path = upload_to_s3(s3_client, local_path, s3_key)

                        if s3_path:
                            # 3. Insert into "첨부파일/이미지" (Attachment) table
                            file_type = get_file_type_from_name(file_name)
                            
                            # MODIFIED SQL: Removed file_size_bytes
                            sql_insert_attachment = """
                            INSERT INTO attachments (
                                announcement_id, file_url, file_type, file_name,
                                local_path, created_at
                            ) VALUES (
                                %s, %s, %s, %s, %s, CURRENT_TIMESTAMP
                            );
                            """
                            # MODIFIED execute: Removed file_size
                            cur.execute(sql_insert_attachment, (
                                announcement_id,
                                s3_path, # The public S3 URL
                                file_type,
                                file_name,
                                s3_key     # The S3 key/path
                            ))
                            print(f"Inserted attachment record: {file_name}")

                        # 4. Clean up local file
                        os.remove(local_path)
                
                print("\nProcessing complete. Committing transaction.")
                
    except (Exception, psycopg2.Error) as e:
        print(f"\nAn error occurred! Transaction is being rolled back.")
        print(f"Error details: {e}")
    finally:
        if conn:
            conn.close()
            print("Database connection closed.")
        
        # Clean up temp dir if it's empty
        if os.path.exists(TEMP_DOWNLOAD_DIR) and not os.listdir(TEMP_DOWNLOAD_DIR):
            os.rmdir(TEMP_DOWNLOAD_DIR)

# --- 4. Run the Script ---
if __name__ == "__main__":
    process_and_insert_data()