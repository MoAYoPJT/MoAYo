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

def match_announcement_id(json_url, announcements):
    """JSON의 url과 announcements의 origin_url을 매칭하여 ID 찾기"""
    json_normalized = normalize_url(json_url)
    
    for ann in announcements:
        ann_normalized = normalize_url(ann['origin_url'])
        
        # 정확히 일치하는 경우
        if json_normalized == ann_normalized:
            return ann['id']
        
        # 부분 일치 (URL 파라미터 순서가 다를 수 있음)
        if json_url in ann['origin_url'] or ann['origin_url'] in json_url:
            return ann['id']
    
    return None

def generate_attachments_sql():
    """attachments INSERT SQL 생성"""
    
    # JSON 파일 경로
    json_file = "../frontend/public/data/extracted_contents_with_content.json"
    if not os.path.exists(json_file):
        json_file = "data/extracted_contents_with_content.json"
    
    if not os.path.exists(json_file):
        print(f"JSON 파일을 찾을 수 없습니다: {json_file}")
        return
    
    # announcements SQL 파일에서 origin_url 추출
    sql_file = "insert_announcements.sql"
    announcements = parse_announcements_sql(sql_file)
    
    if not announcements:
        print("announcements 데이터를 찾을 수 없습니다.")
        print("insert_announcements.sql 파일을 확인하세요.")
        return
    
    print(f"announcements {len(announcements)}개를 찾았습니다.")
    
    # JSON 데이터 로드
    data = load_json_file(json_file)
    if not data:
        return
    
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
    sql_lines.append("-- 주의: announcement_id는 insert_announcements.sql의 순서를 기준으로 추정되었습니다.")
    sql_lines.append("-- 실제 DB의 ID와 다를 수 있으므로 위 조회 결과를 확인하여 수정하세요.")
    sql_lines.append("INSERT INTO attachments (")
    sql_lines.append("    announcement_id,")
    sql_lines.append("    file_url,")
    sql_lines.append("    file_name,")
    sql_lines.append("    created_at")
    sql_lines.append(") VALUES")
    sql_lines.append("")
    
    # attachments 데이터 수집 및 매칭
    attachments_data = []
    matched_count = 0
    unmatched_count = 0
    
    for item in data:
        url = item.get('url', '')
        attachments = item.get('attachments', [])
        
        if attachments:
            # announcement_id 찾기
            announcement_id = match_announcement_id(url, announcements)
            
            for att in attachments:
                filename = att.get('filename', '')
                original_url = att.get('original_url', '')
                
                if filename and original_url:
                    attachments_data.append({
                        'url': url,
                        'announcement_id': announcement_id,
                        'file_url': original_url,
                        'file_name': filename
                    })
                    
                    if announcement_id:
                        matched_count += 1
                    else:
                        unmatched_count += 1
    
    # SQL VALUES 생성
    if attachments_data:
        current_url = None
        for i, att in enumerate(attachments_data):
            # URL이 변경되면 주석 추가
            if att['url'] != current_url:
                current_url = att['url']
                sql_lines.append(f"    -- origin_url: {current_url}")
                if att['announcement_id']:
                    sql_lines.append(f"    -- 매칭된 announcement_id: {att['announcement_id']} (확인 필요)")
                else:
                    sql_lines.append(f"    -- ⚠️ announcement_id를 찾을 수 없습니다. 수동으로 매칭하세요.")
            
            file_url = att['file_url'].replace("'", "''")  # SQL 이스케이프
            file_name = att['file_name'].replace("'", "''")  # SQL 이스케이프
            
            # announcement_id가 있으면 사용, 없으면 NULL
            ann_id = att['announcement_id'] if att['announcement_id'] else 'NULL'
            value = f"    ({ann_id}, '{file_url}', '{file_name}', CURRENT_TIMESTAMP),  -- {att['file_name']}"
            sql_lines.append(value)
    else:
        sql_lines.append("    -- attachments 데이터가 없습니다.")
    
    # 마지막 세미콜론 제거 및 추가
    if sql_lines and sql_lines[-1].endswith(','):
        sql_lines[-1] = sql_lines[-1].rstrip(',') + ';'
    
    sql_lines.append("")
    sql_lines.append("-- ============================================")
    sql_lines.append("-- 참고:")
    sql_lines.append(f"-- 1. 매칭 성공: {matched_count}개, 매칭 실패: {unmatched_count}개")
    sql_lines.append("-- 2. announcement_id가 NULL인 경우, 위 조회 결과를 참고하여 수동으로 매칭하세요.")
    sql_lines.append("-- 3. file_type과 local_path는 제외되었습니다.")
    sql_lines.append("-- ============================================")
    
    # 파일로 저장
    output_file = "insert_attachments.sql"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(sql_lines))
    
    print(f"\nSQL 파일이 생성되었습니다: {output_file}")
    print(f"총 {len(attachments_data)}개의 attachments 데이터를 찾았습니다.")
    print(f"매칭 성공: {matched_count}개, 매칭 실패: {unmatched_count}개")
    if unmatched_count > 0:
        print(f"\n⚠️ {unmatched_count}개의 attachments에 대해 announcement_id를 찾을 수 없습니다.")
        print("위 조회 결과를 참고하여 수동으로 매칭하세요.")

if __name__ == "__main__":
    generate_attachments_sql()
