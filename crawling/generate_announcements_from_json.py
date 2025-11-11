#!/usr/bin/env python3
"""
JSON 파일에서 announcements 데이터를 읽어서 SQL INSERT 문을 생성하는 스크립트
data/extracted_contents_with_content.json 파일을 읽어서 insert_announcements.sql을 생성합니다.
"""

import json
import os
import hashlib
import re
from urllib.parse import urlparse
from datetime import datetime

def load_json_file(file_path):
    """JSON 파일 로드"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"JSON 파일 로드 실패: {e}")
        return None

def generate_content_hash(content):
    """content_text에서 MD5 해시 생성"""
    if not content:
        return None
    return hashlib.md5(content.encode('utf-8')).hexdigest()

def parse_date(date_str):
    """날짜 문자열을 PostgreSQL TIMESTAMPTZ 형식으로 변환"""
    if not date_str:
        return "NULL"
    
    try:
        date_str = date_str.strip()
        
        # 날짜가 아닌 문자열인 경우 (예: '지역경제과')
        if not re.match(r'\d{4}', date_str):
            return "NULL"
        
        # 점(.)을 대시(-)로 변경
        date_str = date_str.replace('.', '-')
        
        # 여러 형식 시도
        formats = [
            '%Y-%m-%d %H:%M:%S',  # '2025-11-06 17:28:38'
            '%Y-%m-%d',           # '2025-11-06'
        ]
        
        dt = None
        for fmt in formats:
            try:
                dt = datetime.strptime(date_str, fmt)
                break
            except ValueError:
                continue
        
        if dt:
            # PostgreSQL TIMESTAMPTZ 형식으로 변환 (한국 시간대 +09)
            # 시간이 있으면 그대로 사용, 없으면 00:00:00 사용
            if '%H:%M:%S' in fmt:
                return f"'{dt.strftime('%Y-%m-%d %H:%M:%S')}+09'"
            else:
                return f"'{dt.strftime('%Y-%m-%d')} 00:00:00+09'"
        else:
            return "NULL"
    except Exception as e:
        print(f"날짜 파싱 실패: {date_str}, 오류: {e}")
        return "NULL"

def get_location_code(office_name):
    """office 이름으로 행정구역코드 반환"""
    location_map = {
        '성동구청': '1120000000',
        '강남구청': '1168000000',
        '서울시청': '1100000000',
        '서울특별시청': '1100000000',
    }
    return location_map.get(office_name, '1100000000')  # 기본값: 서울시

def get_crawling_site_subquery(office_name, url):
    """crawling_site_id를 가져오는 서브쿼리 생성 (공지사항용)"""
    if not office_name or not url:
        return "NULL"
    
    parsed = urlparse(url)
    netloc = parsed.netloc
    path = parsed.path
    query = parsed.query
    
    # 공지사항 URL 패턴 매칭
    if 'sd.go.kr' in netloc:
        # 성동구청 공지사항: selectBbsNttList.do?bbsNo=183&key=1472
        if 'selectBbsNttList' in path or ('bbsNo=183' in query and 'key=1472' in query):
            return "(SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1)"
        else:
            # 기본 공지사항 매칭
            return "(SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND LOWER(crawlsite_url) LIKE '%sd.go.kr%' AND crawlsite_name LIKE '%공지사항%' LIMIT 1)"
    elif 'gangnam.go.kr' in netloc:
        # 강남구청 공지사항: board/B_000001/list.do?mid=FM040101
        if 'B_000001' in path or 'mid=FM040101' in query:
            return "(SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1)"
        else:
            # 기본 공지사항 매칭
            return "(SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND LOWER(crawlsite_url) LIKE '%gangnam.go.kr%' AND crawlsite_name LIKE '%공지사항%' LIMIT 1)"
    elif 'seoul.go.kr' in netloc or 'news.seoul.go.kr' in netloc:
        # 서울시청 공지사항: 여러 URL 패턴 지원
        # 1. news.seoul.go.kr/welfare/archives/ (크롤링된 URL)
        # 2. www.seoul.go.kr/realmnews/in/list.do (DB에 저장된 URL)
        # 3. www.seoul.go.kr/v2012/news/list.html
        # office_name이 '서울특별시청' 또는 '서울시청'이고 category가 'NOTICE'인 경우 매칭
        # source_sites에서 먼저 찾고, 그 site_id로 crawling_sites에서 찾기
        return "(SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1)"
    
    return "NULL"

def escape_sql_string(value):
    """SQL 문자열 이스케이프 처리"""
    if value is None:
        return "NULL"
    # 빈 문자열도 NULL로 처리
    if value == "":
        return "NULL"
    # 작은따옴표를 두 개로 변경
    escaped = str(value).replace("'", "''")
    return f"'{escaped}'"

def generate_announcements_sql():
    """announcements INSERT SQL 생성"""
    
    # JSON 파일 경로 (data 폴더의 파일을 우선 사용)
    json_file = "data/extracted_contents_with_content.json"
    if not os.path.exists(json_file):
        json_file = "../frontend/public/data/extracted_contents_with_content.json"
    
    if not os.path.exists(json_file):
        print(f"JSON 파일을 찾을 수 없습니다: {json_file}")
        return
    
    # JSON 데이터 로드
    data = load_json_file(json_file)
    if not data:
        return
    
    print(f"📁 JSON 파일 경로: {json_file}")
    print(f"📊 총 항목 수: {len(data)}")
    
    # SQL 생성
    sql_lines = []
    sql_lines.append("INSERT INTO announcements (")
    sql_lines.append("    crawling_site_id, origin_url, title, content_hash, content_text, summary,")
    sql_lines.append("    location, thumbnail_url, posted_at, start_at, end_at,")
    sql_lines.append("    announcement_type, status, view_count")
    sql_lines.append(") VALUES")
    
    values_list = []
    skipped_count = 0
    skipped_reasons = {}
    
    for idx, item in enumerate(data):
        skip_reason = None
        
        # extraction_status가 'failed' 또는 'error'인 경우 건너뛰기
        extraction_status = item.get('extraction_status', '')
        if extraction_status in ['failed', 'error']:
            skip_reason = f"extraction_status='{extraction_status}'"
        
        office = item.get('office', '')
        url = item.get('url', '')
        title = item.get('title', '')
        content = item.get('content', '')
        summary = item.get('summary', '')
        thumbnail_url = item.get('thumbnail_url')
        date = item.get('date', '')
        
        # 필수 필드 확인
        if not skip_reason:
            if not url:
                skip_reason = "url 없음"
            elif not title:
                skip_reason = "title 없음"
            elif not office:
                skip_reason = "office 없음"
        
        # crawling_site_id 서브쿼리 생성 및 검증
        if not skip_reason:
            crawling_site_id = get_crawling_site_subquery(office, url)
            if crawling_site_id == "NULL":
                skip_reason = f"crawling_site_id 매칭 실패 (office: {office}, url: {url[:50]}...)"
        
        # 에러가 있는 경우 건너뛰기
        if skip_reason:
            skipped_count += 1
            reason_key = skip_reason.split('(')[0] if '(' in skip_reason else skip_reason
            skipped_reasons[reason_key] = skipped_reasons.get(reason_key, 0) + 1
            continue
        
        # content_hash 생성
        content_hash = generate_content_hash(content)
        
        # location 코드
        location = get_location_code(office)
        
        # 날짜 파싱
        posted_at = parse_date(date)
        
        # SQL 값 생성
        values = [
            crawling_site_id,
            escape_sql_string(url),
            escape_sql_string(title),
            escape_sql_string(content_hash),
            escape_sql_string(content),
            escape_sql_string(summary),
            escape_sql_string(location),
            escape_sql_string(thumbnail_url),
            posted_at,
            "NULL",  # start_at
            "NULL",  # end_at
            escape_sql_string('NOTICE'),  # announcement_type
            escape_sql_string('PUBLISHED'),  # status
            "0"  # view_count
        ]
        
        values_str = "(" + ", ".join(values) + ")"
        values_list.append(values_str)
    
    # VALUES 절 작성
    for idx, value_str in enumerate(values_list):
        if idx < len(values_list) - 1:
            sql_lines.append(value_str + ",")
        else:
            sql_lines.append(value_str)
    
    # ON CONFLICT 절 추가 (중복 URL 처리)
    sql_lines.append("ON CONFLICT (origin_url) DO NOTHING;")
    
    # 출력 파일에 저장
    output_file = "insert_announcements.sql"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("\n".join(sql_lines))
    
    print(f"✅ SQL 파일 생성 완료: {output_file}")
    print(f"📝 총 {len(values_list)}개 항목 생성")
    if skipped_count > 0:
        print(f"⚠️  {skipped_count}개 항목 건너뜀:")
        for reason, count in skipped_reasons.items():
            print(f"   - {reason}: {count}개")

if __name__ == "__main__":
    generate_announcements_sql()

