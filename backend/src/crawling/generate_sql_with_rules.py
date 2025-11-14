#!/usr/bin/env python3
"""
JSON 규칙 파일을 읽어서 SQL에 포함할 수 있는 형식으로 변환
"""
import json
from pathlib import Path

def escape_json_for_sql(json_str: str) -> str:
    """JSON 문자열을 SQL 문자열로 변환 (작은따옴표 이스케이프)"""
    # PostgreSQL에서는 작은따옴표를 두 개로 이스케이프
    return json_str.replace("'", "''")

def load_json_rule(file_path: Path) -> str:
    """JSON 파일을 읽어서 SQL에 사용할 수 있는 문자열로 변환"""
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        json_str = json.dumps(data, ensure_ascii=False, indent=None)
        return escape_json_for_sql(json_str)

