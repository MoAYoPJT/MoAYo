#!/usr/bin/env python3
"""
JSON 파일에서 attachments 데이터를 읽어서 SQL INSERT 문을 생성하는 스크립트
announcements 테이블의 origin_url과 매칭하여 announcement_id를 자동으로 찾습니다.
"""

import json
import os
import re
from urllib.parse import urlparse, urlunparse, parse_qs

def load_json_file(file_path):
    """JSON 파일 로드"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"JSON 파일 로드 실패: {e}")
        return None

def parse_announcements_sql(sql_file):
    """insert_announcements.sql 파일에서 origin_url과 순서를 추출"""
    announcements = []
    
    if not os.path.exists(sql_file):
        print(f"SQL 파일을 찾을 수 없습니다: {sql_file}")
        return announcements
    
    try:
        with open(sql_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # INSERT 문에서 VALUES 부분 찾기
        # 패턴: (crawling_site_id, 'origin_url', 'title', ...)
        pattern = r"\((\d+),\s*'([^']+)',\s*'([^']+)'"
        
        matches = re.finditer(pattern, content)
        for idx, match in enumerate(matches, start=1):
            crawling_site_id = match.group(1)
            origin_url = match.group(2).replace("''", "'")  # SQL 이스케이프 해제
            title = match.group(3).replace("''", "'")
            
            announcements.append({
                'id': idx,  # SQL에서 순서대로 ID 추정 (실제 DB ID와 다를 수 있음)
                'origin_url': origin_url,
                'title': title
            })
    except Exception as e:
        print(f"SQL 파일 파싱 실패: {e}")
    
    return announcements

def normalize_url(url):
    """URL을 정규화하여 비교"""
    if not url:
        return ""
    # URL 파싱
    parsed = urlparse(url)
    # 쿼리 파라미터 정렬
    query_params = parse_qs(parsed.query, keep_blank_values=True)
    # 정규화된 URL 생성
    normalized_query = '&'.join(sorted([f"{k}={v[0]}" for k, v in query_params.items()]))
    normalized = urlunparse((
        parsed.scheme,
        parsed.netloc,
        parsed.path,
        parsed.params,
        normalized_query,
        ''  # fragment 제거
    ))
    return normalized

def generate_subquery_for_announcement_id(origin_url, file_url):
    """
    origin_url과 file_url을 분석하여 announcement_id를 찾는 서브쿼리 생성
    사이트별로 다른 매칭 로직 적용
    """
    if not origin_url or not file_url:
        return "NULL"
    
    parsed_origin = urlparse(origin_url)
    parsed_file = urlparse(file_url)
    
    # 성동구청 (www.sd.go.kr)
    if 'www.sd.go.kr' in parsed_origin.netloc or 'www.sd.go.kr' in parsed_file.netloc:
        # file_url에서 nttNo 파라미터 추출
        file_params = parse_qs(parsed_file.query)
        ntt_no = file_params.get('nttNo', [None])[0]
        if ntt_no:
            # SQL 이스케이프 처리
            ntt_no_escaped = ntt_no.replace("'", "''")
            return f"(SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno={ntt_no_escaped}%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1)"
    
    # 강남구청 (www.gangnam.go.kr)
    if 'gangnam.go.kr' in parsed_origin.netloc:
        # origin_url에서 게시판 ID 추출 (예: /1076129/view.do)
        match = re.search(r'/(\d+)/view\.do', parsed_origin.path)
        if match:
            board_id = match.group(1)
            return f"(SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%/{board_id}/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' LIMIT 1)"
    
    # 서울시청 (news.seoul.go.kr 또는 www.seoul.go.kr)
    if 'seoul.go.kr' in parsed_origin.netloc or 'seoul.go.kr' in parsed_file.netloc:
        # origin_url에서 경로 카테고리 추출 (예: /culture/archives/530845)
        match = re.search(r'/(\w+)/archives/(\d+)', parsed_origin.path)
        if match:
            category = match.group(1)  # culture, economy, welfare 등
            archive_id = match.group(2)
            return f"(SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%/{category}/archives/{archive_id}%' AND LOWER(origin_url) LIKE '%seoul.go.kr%' LIMIT 1)"
    
    # 매칭 실패
    return "NULL"

def generate_attachments_sql():
    """attachments INSERT SQL 생성"""
    
    # JSON 파일 경로 (data 폴더의 파일을 우선 사용)
    json_file = "data/extracted_contents_with_content.json"
    if not os.path.exists(json_file):
        json_file = "../frontend/public/data/extracted_contents_with_content.json"
    
    if not os.path.exists(json_file):
        print(f"JSON 파일을 찾을 수 없습니다: {json_file}")
        return
    
    # announcements SQL 파일 확인 (서브쿼리 방식이므로 파싱 불필요)
    sql_file = "insert_announcements.sql"
    if not os.path.exists(sql_file):
        print(f"⚠️ {sql_file} 파일을 찾을 수 없습니다.")
        print("서브쿼리 방식이므로 파일이 없어도 진행 가능합니다.")
    
    # JSON 데이터 로드
    data = load_json_file(json_file)
    if not data:
        return
    
    print(f"📁 JSON 파일 경로: {json_file}")
    print(f"📊 총 항목 수: {len(data)}")
    
    # SQL 생성
    sql_lines = []
    sql_lines.append("-- ============================================")
    sql_lines.append("-- attachments 테이블 INSERT SQL")
    sql_lines.append("-- file_type과 local_path는 제외")
    sql_lines.append("-- announcements 테이블의 origin_url과 매칭하여 생성")
    sql_lines.append("-- ============================================")
    sql_lines.append("")
    sql_lines.append("-- 1. announcements 테이블 조회 (origin_url 기준)")
    sql_lines.append("SELECT ")
    sql_lines.append("    id,")
    sql_lines.append("    origin_url,")
    sql_lines.append("    title")
    sql_lines.append("FROM announcements")
    sql_lines.append("ORDER BY id;")
    sql_lines.append("")
    sql_lines.append("")
    sql_lines.append("-- 2. attachments INSERT SQL")
    sql_lines.append("-- announcement_id는 file_url의 패턴을 분석하여 announcements 테이블의 origin_url과 매칭합니다.")
    sql_lines.append("-- INSERT ... SELECT 방식으로 변경하여 NULL 문제를 방지합니다.")
    sql_lines.append("")
    
    # attachments 데이터 수집
    attachments_data = []
    skipped_items = []  # filename이나 file_url이 없는 항목 추적
    
    for item in data:
        url = item.get('url', '')
        attachments = item.get('attachments', [])
        
        if attachments:
            for att in attachments:
                filename = att.get('filename', '')
                # JSON 파일에는 'file_url' 필드가 있음
                file_url = att.get('file_url', '') or att.get('original_url', '')
                
                if filename and file_url:
                    attachments_data.append({
                        'url': url,
                        'file_url': file_url,
                        'file_name': filename
                    })
                else:
                    skipped_items.append({
                        'url': url,
                        'filename': filename,
                        'file_url': file_url
                    })
    
    if skipped_items:
        print(f"⚠️ 건너뛴 항목 수: {len(skipped_items)}")
        for skipped in skipped_items[:5]:  # 처음 5개만 출력
            print(f"  - URL: {skipped['url'][:60]}...")
            print(f"    filename: {skipped['filename']}, file_url: {skipped['file_url'][:50] if skipped['file_url'] else 'None'}...")
    
    # SQL INSERT ... SELECT 생성
    if attachments_data:
        current_url = None
        for i, att in enumerate(attachments_data):
            # URL이 변경되면 주석 추가
            if att['url'] != current_url:
                current_url = att['url']
                sql_lines.append(f"-- origin_url: {current_url}")
            
            file_url = att['file_url'].replace("'", "''")  # SQL 이스케이프
            file_name = att['file_name'].replace("'", "''")  # SQL 이스케이프
            
            # 서브쿼리로 announcement_id 생성
            subquery_conditions = generate_subquery_for_announcement_id(current_url, file_url)
            
            # INSERT ... SELECT 방식으로 변경
            # subquery_conditions는 WHERE 절 조건이므로 파싱 필요
            if 'sd.go.kr' in current_url.lower():
                # 성동구청: progrmNo 추출 (bookingOnlineRcepDetail.do?progrmNo=647 형식)
                match = re.search(r'progrmno=(\d+)', current_url.lower())
                if match:
                    progrm_no = match.group(1)
                    where_condition = f"LOWER(origin_url) LIKE '%progrmno={progrm_no}%' AND LOWER(origin_url) LIKE '%sd.go.kr%'"
                elif 'nttno=' in file_url.lower():
                    # 성동구청: nttNo 추출 (기존 방식)
                    match = re.search(r'nttno=(\d+)', file_url.lower())
                    if match:
                        ntt_no = match.group(1)
                        where_condition = f"LOWER(origin_url) LIKE '%nttno={ntt_no}%' AND LOWER(origin_url) LIKE '%sd.go.kr%'"
                    else:
                        where_condition = "1=0"  # 매칭 실패
                else:
                    where_condition = "1=0"  # 매칭 실패
            elif '/view.do' in current_url.lower() and 'gangnam.go.kr' in current_url.lower():
                # 강남구청: board ID 추출
                match = re.search(r'/(\d+)/view\.do', current_url.lower())
                if match:
                    board_id = match.group(1)
                    where_condition = f"LOWER(origin_url) LIKE '%/{board_id}/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'"
                else:
                    where_condition = "1=0"
            elif '/archives/' in current_url.lower() and 'seoul.go.kr' in current_url.lower():
                # 서울시청: category/archive 추출
                match = re.search(r'/(\w+)/archives/(\d+)', current_url.lower())
                if match:
                    category = match.group(1)
                    archive_id = match.group(2)
                    where_condition = f"LOWER(origin_url) LIKE '%/{category}/archives/{archive_id}%' AND LOWER(origin_url) LIKE '%seoul.go.kr%'"
                else:
                    where_condition = "1=0"
            else:
                where_condition = "1=0"
            
            # INSERT ... SELECT 문 생성
            sql_lines.append(f"INSERT INTO attachments (announcement_id, file_url, file_name, created_at)")
            sql_lines.append(f"SELECT id, '{file_url}', '{file_name}', CURRENT_TIMESTAMP")
            sql_lines.append(f"FROM announcements")
            sql_lines.append(f"WHERE {where_condition}")
            sql_lines.append(f"  AND NOT EXISTS (")
            sql_lines.append(f"    SELECT 1 FROM attachments")
            sql_lines.append(f"    WHERE file_url = '{file_url}'")
            sql_lines.append(f"  )")
            sql_lines.append(f"LIMIT 1;")
            sql_lines.append("")
    else:
        sql_lines.append("-- attachments 데이터가 없습니다.")
    
    sql_lines.append("")
    sql_lines.append("-- ============================================")
    sql_lines.append("-- 참고:")
    sql_lines.append(f"-- 1. 총 {len(attachments_data)}개의 attachments 데이터를 생성했습니다.")
    sql_lines.append("-- 2. announcement_id는 서브쿼리로 동적으로 매칭됩니다.")
    sql_lines.append("-- 3. 매칭 실패 시 NULL이 반환될 수 있습니다 (정상 동작).")
    sql_lines.append("-- 4. file_type과 local_path는 제외되었습니다.")
    sql_lines.append("-- ============================================")
    
    # 파일로 저장
    output_file = "insert_attachments.sql"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(sql_lines))
    
    print(f"\nSQL 파일이 생성되었습니다: {output_file}")
    print(f"총 {len(attachments_data)}개의 attachments 데이터를 찾았습니다.")
    print("announcement_id는 서브쿼리로 동적으로 매칭됩니다.")

if __name__ == "__main__":
    generate_attachments_sql()
