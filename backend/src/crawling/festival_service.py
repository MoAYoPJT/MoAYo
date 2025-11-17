"""
축제(FESTIVAL) 전용 크롤링 서비스
목록은 API로, 상세페이지는 HTML 파싱으로 처리
"""

import re
import logging
from typing import Dict
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)


def _build_festival_html(detail_info: Dict, soup: BeautifulSoup) -> str:
    """
    축제 상세 정보를 보기 좋은 HTML 구조로 재구성

    Args:
        detail_info: 추출된 축제 상세 정보 딕셔너리
        soup: BeautifulSoup 객체 (원본 HTML에서 추가 요소 추출용)

    Returns:
        재구성된 HTML 문자열
    """
    html_parts = []

    # 1. 축제 개요 섹션
    overview_html = ""
    overview_elem = soup.select_one('.slide_content.fst')
    if overview_elem:
        # 더보기 버튼 제거
        more_btn = overview_elem.select_one('.more_pc_btn')
        if more_btn:
            more_btn.decompose()
        overview_html = str(overview_elem)
    elif detail_info.get('overview'):
        overview_html = f'<div class="slide_content fst">{detail_info["overview"]}</div>'

    # 2. 행사 내용 섹션
    program_html = ""
    program_elem = soup.select_one('.m_more .slide_content.lst')
    if program_elem:
        # p 태그 내부 내용만 추출 (p 태그 자체는 제외)
        program_content = program_elem.decode_contents()
        # [행사내용] 텍스트 제거
        program_content = program_content.replace('[행사내용]', '').replace('<span class="block"></span>', '').strip()
        program_html = f'<div class="m_more"><p class="slide_content lst">{program_content}</p></div>'
    elif detail_info.get('program_content'):
        # program_content에서 [행사내용] 제거
        program_text = detail_info["program_content"]
        program_text = program_text.replace('[행사내용]', '').replace('<span class="block"></span>', '').strip()
        program_html = f'<div class="m_more"><p class="slide_content lst">{program_text}</p></div>'

    # 3. 포스터 이미지
    poster_html = ""
    poster_url = detail_info.get('poster_image_url')
    if not poster_url:
        # 원본 HTML에서 포스터 이미지 찾기
        poster_img = soup.select_one('.detail_img_box img[src]')
        if poster_img:
            poster_url = poster_img.get('src', '')

    if poster_url:
        poster_alt = detail_info.get('title', '축제 포스터')
        # 원본 HTML에서 alt 텍스트 가져오기
        if not poster_alt or poster_alt == '축제 포스터':
            poster_img_elem = soup.select_one('.detail_img_box img[src]')
            if poster_img_elem:
                alt_text = poster_img_elem.get('alt', '')
                if alt_text:
                    poster_alt = alt_text

        poster_html = f'''<div class="detail_img_box">
    <a href="{poster_url}" target="_blank">
        <img src="{poster_url}" alt="{poster_alt}">
    </a>
</div>'''

    # 4. 행사 일정 (날짜) - 별도 섹션으로 구조화
    schedule_html = ""
    if detail_info.get('start_at') and detail_info.get('end_at'):
        # 날짜 형식을 "2025-10-15" -> "2025.10.15"로 변환
        start_date = detail_info['start_at'].replace('-', '.')
        end_date = detail_info['end_at'].replace('-', '.')
        date_str = f"{start_date} ~ {end_date}"
        schedule_html = f'''<div class="festival_schedule">
    <div class="schedule_label">행사 일정</div>
    <div class="schedule_date">{date_str}</div>
</div>'''

    # 5. 상세 정보 (위치, 가격, 주최, 전화번호, 홈페이지) - 날짜 제외
    info_items = []

    # 위치
    location = detail_info.get('location', '')
    if location:
        info_items.append(f'<li><strong>위치:</strong> {location}</li>')

    # 가격
    price_info = detail_info.get('price_info', '')
    if price_info:
        info_items.append(f'<li><strong>가격:</strong> {price_info}</li>')

    # 주최
    management_org = detail_info.get('management_org', '')
    if management_org:
        info_items.append(f'<li><strong>주최:</strong> {management_org}</li>')

    # 전화번호
    management_tel = detail_info.get('management_tel', '') or detail_info.get('telephone', '')
    if management_tel:
        # +82- 같은 국가 코드 제거
        tel_clean = management_tel.replace('+82-', '0').replace('+82', '0')
        info_items.append(f'<li><strong>전화번호:</strong> <a href="tel:{tel_clean}">{tel_clean}</a></li>')

    # 리스트 박스 (공식 홈페이지 제외)
    info_box_html = ""
    if info_items:
        info_box_html = f'''<div class="img_info_box">
    <ul>
        {''.join(info_items)}
    </ul>
</div>'''

    # 공식 홈페이지 버튼 (별도로 처리)
    homepage_button_html = ""
    homepage_url = detail_info.get('homepage_url', '')
    if homepage_url:
        # HTML 태그가 포함되어 있으면 텍스트만 추출
        if '<a' in homepage_url:
            homepage_soup = BeautifulSoup(homepage_url, 'html.parser')
            homepage_link = homepage_soup.find('a')
            if homepage_link:
                homepage_url = homepage_link.get('href', '')
        homepage_button_html = f'<div class="homepage_button_wrapper"><a class="homepage_link_btn" href="{homepage_url}" target="_blank" title="새창 열림">공식 홈페이지</a></div>'

    # 전체 HTML 조합
    sections = []

    # poster_info_content (축제 개요만)
    if overview_html:
        sections.append(f'''<div class="poster_info_content" role="application">
    <div class="blind">행사 내용</div>
    <div class="m_img_fst">{overview_html}</div>
</div>''')

    # 행사 일정 섹션 (별도로 구조화)
    if schedule_html:
        sections.append(schedule_html)

    # poster_detail_wrap (포스터 이미지 + 상세 정보)
    # 포스터 이미지는 맨 위 중앙, 리스트는 아래, 행사 내용, 공식 홈페이지 버튼은 중앙
    if poster_html or info_box_html or program_html or homepage_button_html:
        detail_area_parts = []
        # 1. 포스터 이미지 (맨 위 중앙)
        if poster_html:
            detail_area_parts.append(f'<div class="poster_image_wrapper">{poster_html}</div>')
        # 2. 리스트 (아래)
        if info_box_html:
            detail_area_parts.append(info_box_html)
        # 3. 행사 내용 (리스트와 공식 홈페이지 버튼 사이)
        if program_html:
            detail_area_parts.append(program_html)
        # 4. 공식 홈페이지 버튼 (중앙)
        if homepage_button_html:
            detail_area_parts.append(homepage_button_html)

        sections.append(f'''<div class="poster_detail_wrap" role="application" aria-labelledby="poster_detail_head">
    <div class="poster_detail_area">
        {''.join(detail_area_parts)}
    </div>
</div>''')

    if not sections:
        return ""

    # CSS 스타일 정의
    css_style = '''<style>
.festival-detail-container {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: #333;
    line-height: 1.6;
}

.poster_detail {
    width: 100%;
    margin: 0 auto;
}

.poster_detail .inner {
    max-width: 1200px;
    margin: 0 auto;
    padding: 20px;
}

/* 축제 개요 및 행사 내용 */
.poster_info_content {
    margin-bottom: 30px;
}

.poster_info_content .slide_content.fst {
    font-size: 16px;
    line-height: 1.8;
    color: #555;
    margin-bottom: 20px;
    position: relative;
}

/* 더보기 버튼 스타일 */
.more_pc_btn {
    display: inline-block;
    margin-top: 10px;
    padding: 8px 16px;
    background-color: #f5f5f5;
    color: #667eea;
    border: 1px solid #e0e0e0;
    border-radius: 4px;
    font-size: 14px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.3s ease;
    text-decoration: none;
}

.more_pc_btn:hover {
    background-color: #667eea;
    color: white;
    border-color: #667eea;
}

.poster_info_content .m_more {
    margin-top: 20px;
}

.poster_info_content .slide_content.lst {
    font-size: 15px;
    line-height: 1.8;
    color: #666;
}

/* 행사 일정 섹션 */
.festival_schedule {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 25px 30px;
    border-radius: 12px;
    margin: 30px 0;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.festival_schedule .schedule_label {
    font-size: 14px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 10px;
    opacity: 0.9;
}

.festival_schedule .schedule_date {
    font-size: 24px;
    font-weight: bold;
    letter-spacing: 0.5px;
}

/* 포스터 및 상세 정보 영역 */
.poster_detail_wrap {
    margin-top: 30px;
}

.poster_detail_area {
    display: flex;
    flex-direction: column;
    gap: 30px;
    align-items: stretch;
}

/* 포스터 이미지 래퍼 (중앙 정렬) */
.poster_image_wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 100%;
}

/* 포스터 이미지 */
.detail_img_box {
    max-width: 500px;
    width: 100%;
}

.detail_img_box img {
    width: 100%;
    height: auto;
    border-radius: 8px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
    transition: transform 0.3s ease;
}

.detail_img_box img:hover {
    transform: scale(1.02);
}

.detail_img_box a {
    display: block;
    text-decoration: none;
}

/* 상세 정보 박스 */
.img_info_box {
    width: 100%;
}

.img_info_box ul {
    list-style: none;
    padding: 0;
    margin: 0;
}

.img_info_box li {
    padding: 15px 0;
    border-bottom: 1px solid #e5e5e5;
    display: flex;
    align-items: flex-start;
    gap: 10px;
}

.img_info_box li:last-child {
    border-bottom: none;
}

.img_info_box li strong {
    min-width: 100px;
    font-weight: 600;
    color: #333;
    font-size: 15px;
}

.img_info_box li p,
.img_info_box li a {
    color: #666;
    font-size: 15px;
    margin: 0;
    flex: 1;
}

.img_info_box li a {
    color: #667eea;
    text-decoration: none;
    transition: color 0.2s ease;
}

.img_info_box li a:hover {
    color: #764ba2;
    text-decoration: underline;
}

/* 공식 홈페이지 버튼 래퍼 (중앙 정렬) */
.homepage_button_wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 100%;
    margin-top: 10px;
}

/* 공식 홈페이지 버튼 */
.homepage_link_btn {
    display: inline-block;
    padding: 12px 32px;
    background-color: white;
    color: #333;
    border: 1px solid #e0e0e0;
    border-radius: 8px;
    font-size: 15px;
    font-weight: 500;
    text-decoration: none;
    transition: all 0.3s ease;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.homepage_link_btn:hover {
    background-color: #f5f5f5;
    border-color: #d0d0d0;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

/* 반응형 디자인 */
@media (max-width: 768px) {
    .poster_detail .inner {
        padding: 15px;
    }

    .detail_img_box {
        max-width: 100%;
    }

    .festival_schedule {
        padding: 20px;
    }

    .festival_schedule .schedule_date {
        font-size: 20px;
    }

    .img_info_box li {
        flex-direction: column;
        gap: 5px;
    }

    .img_info_box li strong {
        min-width: auto;
    }
}

@media (max-width: 480px) {
    .festival_schedule .schedule_date {
        font-size: 18px;
    }

    .poster_info_content .slide_content.fst,
    .poster_info_content .slide_content.lst {
        font-size: 14px;
    }
}
</style>'''

    # 최종 HTML 구조 (CSS 포함)
    html_content = f'''{css_style}
<section class="poster_detail festival-detail-container" role="region">
    <div class="inner">
        {''.join(sections)}
    </div>
</section>'''

    return html_content


def normalize_area_name_for_location(area_name: str) -> str:
    """
    areaNm을 announcements.location에 저장할 형식으로 정규화
    DB의 region_codes 테이블 형식과 일치시킴 (예: "서울특별시 서초구")

    변환 예시:
    - "서울 서초구" -> "서울특별시 서초구"
    - "인천 남동구" -> "인천광역시 남동구"
    - "부산 해운대구" -> "부산광역시 해운대구"
    - "전북특별자치도 완주군" -> "전북특별자치도 완주군" (이미 정규화됨)
    - "충청남도 홍성군" -> "충청남도 홍성군" (이미 정규화됨)

    Args:
        area_name: 지역명 (예: "서울 서초구", "인천 남동구", "전북특별자치도 완주군")

    Returns:
        정규화된 지역명 (DB의 region_codes.region_name 형식과 일치)
    """
    if not area_name:
        return "전국"

    area_name = area_name.strip()

    # 이미 정규화된 형식인 경우 그대로 반환
    # "서울특별시", "부산광역시", "전북특별자치도", "충청남도" 등이 포함되어 있으면 정규화됨
    if '특별시' in area_name or '광역시' in area_name or '특별자치도' in area_name or '도' in area_name:
        return area_name

    # 약식 형식을 정규화: "서울 서초구" -> "서울특별시 서초구"
    parts = area_name.split()
    if len(parts) >= 2:
        city = parts[0]
        district = ' '.join(parts[1:])

        # 시/도 변환 규칙 (약식 -> 정규화 형식)
        city_mapping = {
            '서울': '서울특별시',
            '부산': '부산광역시',
            '대구': '대구광역시',
            '인천': '인천광역시',
            '광주': '광주광역시',
            '대전': '대전광역시',
            '울산': '울산광역시',
            '세종': '세종특별자치시',
            '경기': '경기도',
            '강원': '강원특별자치도',
            '충북': '충청북도',
            '충남': '충청남도',
            '전북': '전북특별자치도',
            '전남': '전라남도',
            '경북': '경상북도',
            '경남': '경상남도',
            '제주': '제주특별자치도'
        }

        normalized_city = city_mapping.get(city, city)
        return f"{normalized_city} {district}"

    # 토큰이 1개인 경우 (예: "서울", "부산")
    # 이 경우도 변환 시도
    if len(parts) == 1:
        city = parts[0]
        city_mapping = {
            '서울': '서울특별시',
            '부산': '부산광역시',
            '대구': '대구광역시',
            '인천': '인천광역시',
            '광주': '광주광역시',
            '대전': '대전광역시',
            '울산': '울산광역시',
            '세종': '세종특별자치시',
            '경기': '경기도',
            '강원': '강원특별자치도',
            '충북': '충청북도',
            '충남': '충청남도',
            '전북': '전북특별자치도',
            '전남': '전라남도',
            '경북': '경상북도',
            '경남': '경상남도',
            '제주': '제주특별자치도'
        }
        normalized_city = city_mapping.get(city, city)
        return normalized_city

    return area_name


