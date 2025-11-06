#!/usr/bin/env python3
"""
JSON 파일에서 content와 thumbnail_url을 읽어서 
announcements 테이블의 content_text와 thumbnail_url을 업데이트하는 SQL 생성
"""

import json
import os
import re

def escape_sql_string(value):
    """SQL 문자열 이스케이프 처리"""
    if value is None:
        return "NULL"
    # 작은따옴표를 두 개로 변경
    escaped = str(value).replace("'", "''")
    return f"'{escaped}'"

def generate_update_sql():
    """announcements 테이블의 content_text와 thumbnail_url 업데이트 SQL 생성"""
    
    # JSON 파일 경로
    json_file = "data/extracted_contents_with_content.json"
    if not os.path.exists(json_file):
        json_file = "../frontend/public/data/extracted_contents_with_content.json"
    
    if not os.path.exists(json_file):
        print(f"JSON 파일을 찾을 수 없습니다: {json_file}")
        return
    
    # JSON 데이터 로드
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"📁 JSON 파일 경로: {json_file}")
    print(f"📊 총 항목 수: {len(data)}")
    
    # SQL 생성
    sql_lines = []
    sql_lines.append("BEGIN;")
    sql_lines.append("")
    sql_lines.append("-- announcements 테이블의 content_text와 thumbnail_url 업데이트")
    sql_lines.append("-- origin_url을 기준으로 매칭하여 업데이트")
    sql_lines.append("")
    
    updated_count = 0
    skipped_count = 0
    
    for item in data:
        url = item.get('url', '')
        content = item.get('content', '')
        thumbnail_url = item.get('thumbnail_url', '')
        
        if not url:
            skipped_count += 1
            continue
        
        # content가 없으면 스킵
        if not content:
            skipped_count += 1
            continue
        
        # URL 이스케이프
        url_escaped = url.replace("'", "''")
        
        # content 이스케이프
        content_escaped = escape_sql_string(content)
        
        # thumbnail_url 이스케이프
        thumbnail_url_escaped = escape_sql_string(thumbnail_url) if thumbnail_url else "NULL"
        
        # origin_url에서 progrmNo 추출 (성동구청)
        progrm_no = None
        if 'progrmNo=' in url:
            match = re.search(r'progrmno=(\d+)', url.lower())
            if match:
                progrm_no = match.group(1)
        
        # origin_url에서 board ID 추출 (강남구청)
        board_id = None
        if '/view.do' in url and 'gangnam.go.kr' in url:
            match = re.search(r'/(\d+)/view\.do', url.lower())
            if match:
                board_id = match.group(1)
        
        # WHERE 조건 생성
        if progrm_no:
            # 성동구청: progrmNo로 매칭
            where_condition = f"LOWER(origin_url) LIKE '%progrmno={progrm_no}%' AND LOWER(origin_url) LIKE '%sd.go.kr%'"
        elif board_id:
            # 강남구청: board ID로 매칭
            where_condition = f"LOWER(origin_url) LIKE '%/{board_id}/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'"
        else:
            # 전체 URL로 매칭 (정확한 매칭)
            where_condition = f"origin_url = '{url_escaped}'"
        
        # UPDATE SQL 생성
        sql_lines.append(f"-- origin_url: {url}")
        sql_lines.append(f"UPDATE announcements")
        sql_lines.append(f"SET content_text = {content_escaped},")
        sql_lines.append(f"    thumbnail_url = {thumbnail_url_escaped}")
        sql_lines.append(f"WHERE {where_condition};")
        sql_lines.append("")
        
        updated_count += 1
    
    sql_lines.append("COMMIT;")
    sql_lines.append("")
    
    # SQL 파일 저장
    output_file = "update_announcements_content.sql"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(sql_lines))
    
    print(f"✅ SQL 파일 생성 완료: {output_file}")
    print(f"📝 총 {updated_count}개 항목 업데이트 SQL 생성")
    if skipped_count > 0:
        print(f"⚠️  {skipped_count}개 항목 스킵 (url 또는 content 없음)")

if __name__ == "__main__":
    generate_update_sql()

