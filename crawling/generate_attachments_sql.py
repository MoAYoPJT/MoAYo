#!/usr/bin/env python3
"""
attachments 테이블에 INSERT SQL을 생성하는 스크립트
announcements 테이블의 id와 origin_url을 기준으로 attachments를 연결합니다.
"""

import json
import os
from urllib.parse import urlparse
from pathlib import Path

def extract_filename_from_url(url):
    """URL에서 파일명 추출"""
    if not url:
        return None
    parsed = urlparse(url)
    path = parsed.path
    filename = os.path.basename(path)
    # URL 인코딩된 파일명 처리
    if '%' in filename:
        from urllib.parse import unquote
        filename = unquote(filename)
    return filename if filename else None

def generate_attachments_sql():
    """
    announcements 테이블을 조회하고 attachments를 연결하는 SQL 생성
    """
    
    # 1. 먼저 announcements 테이블을 조회하는 SQL
    select_sql = """-- ============================================
-- 1. announcements 테이블 조회 (origin_url 기준)
-- ============================================
SELECT 
    id,
    origin_url,
    title
FROM announcements
ORDER BY id;
"""
    
    # 2. attachments INSERT SQL 템플릿
    # file_type과 local_path는 제외
    insert_template = """-- ============================================
-- 2. attachments 테이블 INSERT SQL
-- file_type과 local_path는 제외
-- ============================================
INSERT INTO attachments (
    announcement_id,
    file_url,
    file_name,
    created_at
) VALUES
"""
    
    # 3. 실제 데이터를 채우기 위한 SQL 생성
    # 여기서는 예시로 만들고, 실제 데이터는 JSON이나 다른 소스에서 가져와야 합니다
    
    output = []
    output.append("=" * 80)
    output.append("attachments 테이블 조회 및 삽입 SQL")
    output.append("=" * 80)
    output.append("")
    output.append(select_sql)
    output.append("")
    output.append(insert_template)
    output.append("    -- 실제 데이터는 아래 예시를 참고하여 작성하세요")
    output.append("    -- 예시:")
    output.append("    -- (1, 'https://example.com/file.pdf', 'file.pdf', CURRENT_TIMESTAMP),")
    output.append("    -- (1, 'https://example.com/image.jpg', 'image.jpg', CURRENT_TIMESTAMP),")
    output.append("    -- (2, 'https://example.com/doc.hwp', 'doc.hwp', CURRENT_TIMESTAMP);")
    output.append("")
    output.append("=" * 80)
    output.append("참고: file_type과 local_path는 제외되었습니다.")
    output.append("=" * 80)
    
    return "\n".join(output)

if __name__ == "__main__":
    sql_content = generate_attachments_sql()
    print(sql_content)
    
    # SQL 파일로 저장
    output_file = "insert_attachments.sql"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(sql_content)
    print(f"\nSQL 파일이 생성되었습니다: {output_file}")
