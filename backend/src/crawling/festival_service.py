"""
축제(FESTIVAL) 전용 크롤링 서비스
목록은 API로, 상세페이지는 HTML 파싱으로 처리
"""

import json
import re
import logging
import time
from typing import Dict, List, Optional
from pathlib import Path
from datetime import datetime
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

# crawling 디렉토리의 festival_crawler import
from .festival_crawler import FestivalCrawler

logger = logging.getLogger(__name__)


def extract_festival_detail_from_html(detail_url: str) -> Optional[Dict]:
    """
    축제 상세 페이지 HTML에서 정보 추출

    Args:
        detail_url: 상세 페이지 URL

    Returns:
        추출된 상세 정보 딕셔너리
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        }

        response = requests.get(detail_url, headers=headers, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        detail_info = {}

        # 1. 제목
        title_elem = soup.select_one('h2#festival_head, #festival_head')
        if title_elem:
            detail_info['title'] = title_elem.get_text(strip=True)

        # 2. 서브타이틀
        sub_title_elem = soup.select_one('.sub_title')
        if sub_title_elem:
            detail_info['sub_title'] = sub_title_elem.get_text(strip=True)

        # 3. 축제 기간 (시작일/종료일)
        schedule_elem = soup.select_one('.schedule span')
        if schedule_elem:
            schedule_text = schedule_elem.get_text(strip=True)
            # "2025.10.24 ~ 2025.10.26" 형식 파싱
            date_match = re.search(r'(\d{4}\.\d{2}\.\d{2})\s*~\s*(\d{4}\.\d{2}\.\d{2})', schedule_text)
            if date_match:
                start_date = date_match.group(1).replace('.', '-')
                end_date = date_match.group(2).replace('.', '-')
                detail_info['start_at'] = start_date
                detail_info['end_at'] = end_date

        # 4. 축제 개요
        overview_elem = soup.select_one('.slide_content.fst')
        if overview_elem:
            overview_text = overview_elem.get_text(strip=True)
            detail_info['overview'] = overview_text

        # 5. 행사 내용
        program_elem = soup.select_one('.m_more .slide_content.lst')
        if program_elem:
            program_text = program_elem.get_text(strip=True)
            detail_info['program_content'] = program_text

        # 본문 HTML 추출은 나중에 재구성하므로 여기서는 데이터만 추출
        # HTML 재구성은 모든 데이터 추출 후에 수행

        # 6. 상세 이미지 (슬라이드)
        detail_images = []
        slide_images = soup.select('.swiper-slide .imgClick[style*="background"]')
        for img in slide_images:
            style = img.get('style', '')
            match = re.search(r'url\(([^)]+)\)', style)
            if match:
                img_url = match.group(1).strip('\'"')
                if img_url and 'default_detail' not in img_url:
                    detail_images.append(img_url)

        # 팝업 이미지도 추가
        popup_images = soup.select('.inner_slide img[src]')
        for img in popup_images:
            img_url = img.get('src', '')
            if img_url and 'default_detail' not in img_url:
                if img_url not in detail_images:
                    detail_images.append(img_url)

        if detail_images:
            detail_info['detail_images'] = detail_images

        # 7. 포스터 이미지
        poster_img = soup.select_one('.detail_img_box img[src]')
        if poster_img:
            poster_url = poster_img.get('src', '')
            if poster_url and 'default_detail' not in poster_url:
                detail_info['poster_image_url'] = poster_url

        # 8. 위치, 가격, 주최, 전화번호
        info_items = soup.select('.img_info_box li')
        for li in info_items:
            ico = li.select_one('.info_ico')
            content = li.select_one('.info_content')
            if ico and content:
                ico_class = ' '.join(ico.get('class', []))
                text = content.get_text(strip=True)

                if 'location' in ico_class:
                    detail_info['location'] = text
                elif 'price' in ico_class:
                    detail_info['price_info'] = text
                elif 'partner' in ico_class:
                    detail_info['management_org'] = text
                elif 'tell' in ico_class:
                    detail_info['management_tel'] = text

        # 9. 공식 홈페이지
        homepage_link = soup.select_one('.homepage_link_btn[href]')
        if homepage_link:
            homepage_url = homepage_link.get('href', '')
            detail_info['homepage_url'] = homepage_url

        # 10. 위도/경도 (JavaScript 변수에서 추출)
        script_tags = soup.find_all('script')
        for script in script_tags:
            script_text = script.string or ''
            lat_match = re.search(r"var\s+lat\s*=\s*['\"]([^'\"]+)['\"]", script_text)
            lang_match = re.search(r"var\s+lang\s*=\s*['\"]([^'\"]+)['\"]", script_text)

            if lat_match and lang_match:
                detail_info['latitude'] = lat_match.group(1)
                detail_info['longitude'] = lang_match.group(1)
                break

        # 11. 좋아요 수, 공유 수
        like_cnt = soup.select_one('#spanLikeCnt')
        if like_cnt:
            try:
                detail_info['like_count'] = int(like_cnt.get_text(strip=True))
            except:
                pass

        pub_cnt = soup.select_one('#spanPubCnt')
        if pub_cnt:
            try:
                detail_info['share_count'] = int(pub_cnt.get_text(strip=True))
            except:
                pass

        # 12. Schema.org JSON-LD 데이터 추출
        schema_script = soup.find('script', type='application/ld+json', id='schema')
        if schema_script:
            try:
                schema_data = json.loads(schema_script.string)
                if 'itinerary' in schema_data and len(schema_data['itinerary']) > 0:
                    attraction = schema_data['itinerary'][0]

                    # 주소 정보
                    if 'address' in attraction:
                        addr = attraction['address']
                        detail_info['full_address'] = {
                            'street_address': addr.get('streetAddress', ''),
                            'address_locality': addr.get('addressLocality', ''),
                            'address_region': addr.get('addressRegion', ''),
                            'postal_code': addr.get('postalCode', ''),
                            'address_country': addr.get('addressCountry', '')
                        }
                        # location이 없으면 addressRegion 사용
                        if 'location' not in detail_info and addr.get('addressRegion'):
                            detail_info['location'] = addr.get('addressRegion')

                    # 전화번호
                    if 'telephone' in attraction:
                        detail_info['telephone'] = attraction['telephone']

                    # 이미지
                    if 'image' in attraction:
                        detail_info['schema_images'] = attraction['image']
            except:
                pass

        # HTML 재구성: 보기 좋은 구조로 정리
        html_content = _build_festival_html(detail_info, soup)
        if html_content:
            detail_info['html_content'] = html_content
            detail_info['content'] = html_content

            # 텍스트만 추출
            text_soup = BeautifulSoup(html_content, 'html.parser')
            detail_info['text_content'] = text_soup.get_text(separator='\n', strip=True)

        return detail_info if detail_info else None

    except Exception as e:
        logger.error(f"상세 페이지 파싱 오류 ({detail_url}): {e}")
        return None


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


def generate_festival_sql_insert(
    festival_data: Dict,
    crawling_site_id: Optional[int] = None,
    region_name: str = "전국"
) -> str:
    """
    축제 데이터를 SQL INSERT 문으로 변환

    Args:
        festival_data: 축제 데이터 (API 목록 + 상세 정보 병합)
        crawling_site_id: crawling_sites.id (None이면 서브쿼리로 조회)
        region_name: 지역명 (기본값: "전국")

    Returns:
        SQL INSERT 문 문자열
    """
    # 필수 필드
    fstvl_cntnts_id = festival_data.get('fstvlCntntsId', '')
    title = festival_data.get('title') or festival_data.get('cntntsNm', '')
    origin_url = f"https://korean.visitkorea.or.kr/kfes/detail/fstvlDetail.do?fstvlCntntsId={fstvl_cntnts_id}"

    # 지역 정보 (축제의 실제 지역 정보 우선 사용)
    # 1순위: areaNm (API 목록에서 가져온 지역)
    # 2순위: 상세페이지에서 추출한 location
    # 3순위: region_name (fallback, 기본값 "전국")
    area_nm = festival_data.get('areaNm', '').strip() if festival_data.get('areaNm') else ''
    detail_location = festival_data.get('location', '').strip() if festival_data.get('location') else ''

    if area_nm:
        # areaNm이 있으면 정규화해서 사용
        location = normalize_area_name_for_location(area_nm)
    elif detail_location:
        # 상세페이지에서 추출한 location이 있으면 사용
        location = normalize_area_name_for_location(detail_location)
    else:
        # 둘 다 없으면 region_name 사용 (fallback)
        # 하지만 축제는 반드시 지역 정보가 있어야 하므로 경고 로그 출력
        logger.warning(f"축제 지역 정보를 찾을 수 없습니다. title={title}, fstvlCntntsId={fstvl_cntnts_id}, fallback={region_name}")
        location = region_name

    # 본문 내용 (기존 크롤링 시스템과 동일하게 HTML 우선 사용)
    # HTML이 있으면 HTML 사용, 없으면 텍스트 사용
    html_content = festival_data.get('content') or festival_data.get('html_content')
    text_content = festival_data.get('text_content', '')

    if html_content:
        # HTML이 있으면 HTML 사용
        content_text = html_content
    else:
        # HTML이 없으면 텍스트 사용 (개요 + 행사내용)
        overview = festival_data.get('overview') or festival_data.get('fstvlOutlCn', '')
        program = festival_data.get('program_content') or festival_data.get('fstvlCrmnCn', '')
        content_text = f"{overview}\n\n{program}".strip() if (overview or program) else text_content

    # 요약 (200자 제한) - 텍스트에서 추출
    overview = festival_data.get('overview') or festival_data.get('fstvlOutlCn', '')
    summary = overview[:200] if overview else None

    # 썸네일 이미지
    thumbnail_url = festival_data.get('poster_image_url') or festival_data.get('dispFstvlCntntsImgRout')

    # 날짜 파싱
    start_at = festival_data.get('start_at') or festival_data.get('fstvlBgngDe', '').replace('.', '-')
    end_at = festival_data.get('end_at') or festival_data.get('fstvlEndDe', '').replace('.', '-')

    # content_hash 생성
    content_hash = None
    if content_text:
        import hashlib
        content_hash = hashlib.md5(content_text.encode('utf-8')).hexdigest()

    # SQL 값 이스케이프
    def escape_sql(value):
        if value is None:
            return 'NULL'
        if isinstance(value, str):
            # 작은따옴표 이스케이프
            escaped = value.replace("'", "''")
            return f"'{escaped}'"
        return str(value)

    # 날짜 형식 변환 (YYYY-MM-DD -> TIMESTAMPTZ)
    def format_date_for_sql(date_str):
        if not date_str:
            return 'NULL'
        # "2025-10-24" 형식을 "2025-10-24 00:00:00+09:00" 형식으로 변환
        if re.match(r'\d{4}-\d{2}-\d{2}', date_str):
            return f"'{date_str} 00:00:00+09:00'::timestamptz"
        return 'NULL'

    # posted_at는 축제 시작일로 설정 (없으면 현재 시간)
    posted_at = start_at if start_at else None

    # crawling_site_id: 직접 값이 있으면 사용, 없으면 서브쿼리로 조회
    if crawling_site_id is not None:
        crawling_site_id_value = str(crawling_site_id)
    else:
        # location에서 상위 지역 추출 (예: "서울특별시 노원구" -> "서울")
        # 또는 "경기도 구리시" -> "경기도"
        region_keyword = "전국"  # 기본값
        if location and location != "전국":
            # location의 첫 번째 단어 추출
            location_parts = location.split()
            if location_parts:
                first_part = location_parts[0]
                # "서울특별시" -> "서울", "경기도" -> "경기도"
                if '특별시' in first_part:
                    region_keyword = first_part.replace('특별시', '').replace('광역시', '')
                elif '광역시' in first_part:
                    region_keyword = first_part.replace('광역시', '')
                elif '특별자치도' in first_part:
                    region_keyword = first_part.replace('특별자치도', '')
                elif '도' in first_part:
                    region_keyword = first_part
                else:
                    region_keyword = first_part

        # 서브쿼리로 source_sites.name이 '대한민국 구석구석 {지역명}'인 crawling_site_id 조회
        # 예: '대한민국 구석구석 서울', '대한민국 구석구석 경기도'
        # 없으면 '대한민국 구석구석'으로 fallback
        region_keyword_escaped = region_keyword.replace("'", "''")  # SQL 인젝션 방지
        crawling_site_id_value = f"""(
            SELECT cs.id
            FROM crawling_sites cs
            JOIN source_sites ss ON ss.id = cs.site_id
            WHERE cs.category = 'FESTIVAL'
              AND cs.is_active = true
              AND (
                ss.name = '대한민국 구석구석 {region_keyword_escaped}'
                OR ss.name = '대한민국 구석구석'
              )
            ORDER BY
              CASE
                WHEN ss.name = '대한민국 구석구석 {region_keyword_escaped}' THEN 1
                WHEN ss.name = '대한민국 구석구석' THEN 2
                ELSE 3
              END
            LIMIT 1
        )"""

    # INSERT 문 생성
    sql = f"""INSERT INTO announcements (
    crawling_site_id,
    origin_url,
    title,
    content_hash,
    content_text,
    summary,
    location,
    thumbnail_url,
    posted_at,
    start_at,
    end_at,
    announcement_type,
    status,
    view_count
) VALUES (
    {crawling_site_id_value},
    {escape_sql(origin_url)},
    {escape_sql(title)},
    {escape_sql(content_hash)},
    {escape_sql(content_text)},
    {escape_sql(summary)},
    {escape_sql(location)},
    {escape_sql(thumbnail_url)},
    {format_date_for_sql(posted_at)},
    {format_date_for_sql(start_at)},
    {format_date_for_sql(end_at)},
    'FESTIVAL',
    'PUBLISHED',
    0
);"""

    return sql


async def crawl_festivals_and_generate_sql(
    db,
    search_type: str = 'B',  # 인기순
    search_date: str = 'A',  # 개최중
    max_pages: int = 5,
    max_items: Optional[int] = None
) -> Dict:
    """
    축제 목록을 API로 가져오고, 상세페이지를 파싱하여 SQL INSERT 문 생성

    Args:
        db: 데이터베이스 세션
        search_type: 검색 타입 (A: 축제일순, B: 인기순, D: 거리순, F: 먹거리 알리오)
        search_date: 시기 필터 (A: 개최중, B: 개최예정, 01~12: 월별)
        max_pages: 최대 페이지 수
        max_items: 최대 항목 수 (None이면 제한 없음)

    Returns:
        크롤링 결과 및 SQL 파일 경로
    """
    from sqlalchemy import select
    from ..admin.models import CrawlingSite, SourceSite

    # crawling_site_id 조회
    stmt = select(CrawlingSite.id).join(SourceSite).where(
        SourceSite.name == '대한민국 구석구석',
        CrawlingSite.category == 'FESTIVAL'
    ).limit(1)

    result = await db.execute(stmt)
    crawling_site_id = result.scalar_one_or_none()

    if not crawling_site_id:
        return {
            "success": False,
            "error": "crawling_site_id를 찾을 수 없습니다."
        }

    # 축제 크롤러 초기화
    crawler = FestivalCrawler()

    # 1. 목록 API로 가져오기
    logger.info("축제 목록 API 호출 중...")
    festivals = crawler.crawl_festivals(
        search_type=search_type,
        search_date=search_date,
        max_pages=max_pages
    )

    if not festivals:
        return {
            "success": False,
            "error": "축제 목록을 가져올 수 없습니다."
        }

    # max_items 제한 적용
    if max_items:
        festivals = festivals[:max_items]

    logger.info(f"목록 수집 완료: {len(festivals)}개")

    # 2. 상세 페이지 파싱
    enriched_festivals = []
    sql_statements = []

    for idx, festival in enumerate(festivals, 1):
        fstvl_cntnts_id = festival.get('fstvlCntntsId')
        if not fstvl_cntnts_id:
            continue

        logger.info(f"[{idx}/{len(festivals)}] 상세 정보 수집 중: {festival.get('cntntsNm', 'Unknown')}")

        # 상세 페이지 URL
        detail_url = f"https://korean.visitkorea.or.kr/kfes/detail/fstvlDetail.do?fstvlCntntsId={fstvl_cntnts_id}"

        # 상세 정보 추출
        detail_info = extract_festival_detail_from_html(detail_url)

        # 목록 데이터와 상세 정보 병합
        enriched_festival = {**festival}
        if detail_info:
            enriched_festival.update(detail_info)

        enriched_festivals.append(enriched_festival)

        # SQL INSERT 문 생성
        sql = generate_festival_sql_insert(
            enriched_festival,
            crawling_site_id,
            region_name="전국"
        )
        sql_statements.append(sql)

        # API 부하 방지
        if idx < len(festivals):
            time.sleep(1)

    # 3. SQL 파일 저장
    script_dir = Path(__file__).parent.resolve()
    sql_file_path = script_dir / 'data' / 'festival_inserts.sql'
    sql_file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(sql_file_path, 'w', encoding='utf-8') as f:
        f.write("-- 축제 데이터 INSERT 문\n")
        f.write(f"-- 생성일: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"-- 총 {len(sql_statements)}개 항목\n\n")
        f.write("\n".join(sql_statements))

    logger.info(f"SQL 파일 저장 완료: {sql_file_path}")

    # JSON 파일도 저장 (참고용)
    json_file_path = script_dir / 'data' / 'festivals_enriched.json'
    with open(json_file_path, 'w', encoding='utf-8') as f:
        json.dump(enriched_festivals, f, ensure_ascii=False, indent=2)

    return {
        "success": True,
        "message": f"축제 크롤링 완료: {len(enriched_festivals)}개",
        "total_count": len(enriched_festivals),
        "sql_file_path": str(sql_file_path),
        "json_file_path": str(json_file_path)
    }

