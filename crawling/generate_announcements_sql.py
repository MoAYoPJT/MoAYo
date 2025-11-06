import json
import hashlib
from datetime import datetime

def escape_sql_string(s):
    """SQL 문자열에서 작은따옴표를 이스케이프"""
    if s is None:
        return 'NULL'
    return "'" + s.replace("'", "''") + "'"

def get_crawling_site_id(office):
    """office 이름에 따라 crawling_site_id 반환"""
    if "서울특별시청" in office or "서울시청" in office:
        return 1
    elif "강남구청" in office:
        return 5
    elif "성동구청" in office:
        return 8
    else:
        return None

def get_location_code(office):
    """office 이름에 따라 location 코드 반환"""
    if "서울특별시청" in office or "서울시청" in office:
        return '1100000000'
    elif "강남구청" in office:
        return '1168000000'
    elif "성동구청" in office:
        return '1120000000'
    else:
        return None

def parse_date(date_str):
    """날짜 문자열을 PostgreSQL TIMESTAMPTZ 형식으로 변환"""
    if not date_str:
        return 'NULL'
    
    try:
        # "2025.11.06" 형식
        if '.' in date_str and len(date_str.split('.')) == 3:
            date_obj = datetime.strptime(date_str, '%Y.%m.%d')
            return f"'{date_obj.strftime('%Y-%m-%d')} 00:00:00+09'"
        # "2025-11-06 13:19:01" 형식
        elif '-' in date_str and len(date_str.split('-')) >= 3:
            if len(date_str) > 10:
                # 시간까지 포함
                date_obj = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')
                return f"'{date_obj.strftime('%Y-%m-%d %H:%M:%S')}+09'"
            else:
                # 날짜만
                date_obj = datetime.strptime(date_str, '%Y-%m-%d')
                return f"'{date_obj.strftime('%Y-%m-%d')} 00:00:00+09'"
    except:
        pass
    
    return 'NULL'

def generate_content_hash(content):
    """content를 MD5 해시로 변환"""
    if not content:
        return 'NULL'
    return f"'{hashlib.md5(content.encode('utf-8')).hexdigest()}'"

def generate_sql_from_json(json_file_path, sql_file_path):
    """JSON 파일을 읽어서 SQL INSERT 문 생성"""
    
    with open(json_file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    insert_values = []
    
    for item in data:
        # extraction_status가 "success"인 항목만 처리
        if item.get('extraction_status') != 'success':
            continue
        
        # 필수 필드 확인
        if not item.get('title') or not item.get('url') or not item.get('office'):
            continue
        
        crawling_site_id = get_crawling_site_id(item['office'])
        location = get_location_code(item['office'])
        
        if not crawling_site_id or not location:
            continue
        
        # 필드 값 추출 및 처리
        origin_url = item['url']
        title = item['title']
        content = item.get('content', '')
        summary = item.get('summary', '')
        thumbnail_url = item.get('thumbnail_url')
        posted_at = parse_date(item.get('date', ''))
        content_hash = generate_content_hash(content)
        
        # SQL 값 생성
        values = [
            str(crawling_site_id),
            escape_sql_string(origin_url),
            escape_sql_string(title),
            content_hash,
            escape_sql_string(content),
            escape_sql_string(summary),
            f"'{location}'",
            escape_sql_string(thumbnail_url) if thumbnail_url else 'NULL',
            posted_at,
            'NULL',  # start_at
            'NULL',  # end_at
            "'NOTICE'",  # announcement_type
            "'PUBLISHED'",  # status
            '0',  # view_count
        ]
        
        insert_values.append('(' + ', '.join(values) + ')')
    
    # SQL 파일 작성
    if insert_values:
        with open(sql_file_path, 'w', encoding='utf-8') as f:
            f.write("INSERT INTO announcements (\n")
            f.write("    crawling_site_id, origin_url, title, content_hash, content_text, summary,\n")
            f.write("    location, thumbnail_url, posted_at, start_at, end_at,\n")
            f.write("    announcement_type, status, view_count\n")
            f.write(") VALUES\n")
            f.write(",\n".join(insert_values))
            f.write(";\n")
        
        print(f"SQL insert statements generated successfully in {sql_file_path}")
        print(f"Total {len(insert_values)} announcements inserted")
    else:
        print("No valid data to insert")

if __name__ == "__main__":
    json_path = 'data/extracted_contents_with_content.json'
    sql_path = 'insert_announcements.sql'
    generate_sql_from_json(json_path, sql_path)

