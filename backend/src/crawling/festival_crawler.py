"""
대한민국 구석구석 축제 크롤러
API 엔드포인트를 직접 호출하여 축제 데이터를 수집합니다.
"""

import requests
import json
import time
import re
from typing import Dict, List, Optional
from urllib.parse import urljoin
from bs4 import BeautifulSoup


class FestivalCrawler:
    def __init__(self, base_url: str = "https://korean.visitkorea.or.kr"):
        """
        축제 크롤러 초기화
        
        Args:
            base_url: 기본 URL
        """
        self.base_url = base_url
        self.api_endpoint = "/kfes/list/selectWntyFstvlList.do"
        self.session = requests.Session()
        
        # 헤더 설정 (브라우저처럼 보이게)
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
            'Accept': 'application/json, text/javascript, */*; q=0.01',
            'Referer': f'{base_url}/kfes/list/wntyFstvlList.do',
            'X-Requested-With': 'XMLHttpRequest'
        })
    
    def crawl_festivals(
        self,
        search_type: str = 'A',  # A: 축제일순, B: 인기순, D: 거리순, F: 먹거리 알리오
        search_date: str = '',   # A: 개최중, B: 개최예정, 01~12: 월별
        search_area: str = '',   # 지역 코드 (1: 서울, 2: 인천, ...)
        search_cate: str = '',   # 카테고리 (겨울, 먹거리, 힐링, 불꽃놀이, 연인과함께, 문화예술)
        location_x: Optional[float] = None,  # 경도 (거리순일 때 필요)
        location_y: Optional[float] = None,  # 위도 (거리순일 때 필요)
        max_pages: Optional[int] = None  # None이면 전체 수집
    ) -> List[Dict]:
        """
        축제 데이터 크롤링
        
        Args:
            search_type: 검색 타입
            search_date: 시기 필터
            search_area: 지역 필터
            search_cate: 카테고리 필터
            location_x: 경도
            location_y: 위도
            max_pages: 최대 페이지 수 (None이면 전체)
        
        Returns:
            축제 데이터 리스트
        """
        all_festivals = []
        start_idx = 0
        page = 0
        
        while True:
            # 파라미터 설정
            params = {
                'startIdx': start_idx,
                'searchType': search_type,
                'searchDate': search_date,
                'searchArea': search_area,
                'searchCate': search_cate,
                'filterExcluded': 'true'
            }
            
            # 위치 정보 추가 (거리순일 때)
            if location_x is not None and location_y is not None:
                params['locationx'] = str(location_x)
                params['locationy'] = str(location_y)
            
            try:
                # API 호출
                url = urljoin(self.base_url, self.api_endpoint)
                response = self.session.post(url, data=params, timeout=30)
                response.raise_for_status()
                
                # JSON 응답 파싱
                data = response.json()
                
                if not data.get('resultList'):
                    break
                
                festivals = data['resultList']
                total_cnt = data.get('totalCnt', 0)
                current_count = len(festivals)
                
                all_festivals.extend(festivals)
                start_idx += current_count
                page += 1
                
                # 더 이상 데이터가 없거나 마지막 페이지인 경우
                if start_idx >= total_cnt or len(festivals) == 0:
                    break
                
                # 최대 페이지 제한
                if max_pages and page >= max_pages:
                    break
                
                # API 부하 방지를 위한 딜레이
                time.sleep(1)
                
            except requests.exceptions.RequestException as e:
                break
            except json.JSONDecodeError as e:
                break
        
        return all_festivals
    
    def crawl_festival_detail(self, fstvl_cntnts_id: str) -> Optional[Dict]:
        """
        축제 상세 페이지에서 추가 정보를 크롤링
        
        Args:
            fstvl_cntnts_id: 축제 콘텐츠 ID
            
        Returns:
            상세 정보 딕셔너리 (실패 시 None)
        """
        detail_url = f"{self.base_url}/kfes/detail/fstvlDetail.do?fstvlCntntsId={fstvl_cntnts_id}"
        
        # 상세 페이지용 헤더
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Referer': f'{self.base_url}/kfes/list/wntyFstvlList.do'
        }
        
        try:
            response = self.session.get(detail_url, headers=headers, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            detail_info = {}
            
            # 1. 여러 개의 상세 이미지 수집
            detail_images = []
            # 슬라이드 이미지 찾기
            slide_images = soup.select('.swiper-slide .imgClick[style*="background"]')
            for img in slide_images:
                style = img.get('style', '')
                match = re.search(r'url\(([^)]+)\)', style)
                if match:
                    img_url = match.group(1).strip('\'"')
                    if img_url and 'default_detail' not in img_url:
                        detail_images.append(img_url)
            
            # 팝업 이미지 찾기
            popup_images = soup.select('.inner_slide img[src]')
            for img in popup_images:
                img_url = img.get('src', '')
                if img_url and 'default_detail' not in img_url:
                    if img_url not in detail_images:
                        detail_images.append(img_url)
            
            if detail_images:
                detail_info['detail_images'] = detail_images
            
            # 2. 포스터 이미지
            poster_img = soup.select_one('.detail_img_box img[src]')
            if poster_img:
                poster_url = poster_img.get('src', '')
                if poster_url and 'default_detail' not in poster_url:
                    detail_info['thumbnail_url'] = poster_url
            
            # 3. 행사 내용 상세 (더 자세한 정보)
            program_content = soup.select_one('.m_more .slide_content.lst')
            if program_content:
                program_text = program_content.get_text(strip=True)
                if program_text:
                    detail_info['program_content'] = program_text
            
            # 4. 축제 개요 (더 자세한 설명)
            overview_content = soup.select_one('.slide_content.fst')
            if overview_content:
                overview_text = overview_content.get_text(strip=True)
                if overview_text:
                    detail_info['overview'] = overview_text
            
            # 5. 공식 홈페이지 링크 (순수 URL 추출)
            homepage_link = soup.select_one('.homepage_link_btn[href]')
            if homepage_link:
                homepage_url = homepage_link.get('href', '')
                detail_info['homepage_url'] = homepage_url
            
            # 6. 주최/주관 정보
            management_info = soup.select('.img_info_box li')
            for li in management_info:
                ico = li.select_one('.info_ico')
                content = li.select_one('.info_content')
                if ico and content:
                    ico_class = ' '.join(ico.get('class', []))
                    text = content.get_text(strip=True)
                    
                    if 'partner' in ico_class:
                        detail_info['management_org'] = text
                    elif 'tell' in ico_class:
                        detail_info['management_tel'] = text
                    elif 'price' in ico_class:
                        detail_info['price_info'] = text
                    elif 'location' in ico_class:
                        detail_info['location'] = text
            
            # 7. 지도 좌표 (스크립트에서 추출)
            script_tags = soup.find_all('script')
            for script in script_tags:
                script_text = script.string or ''
                # lat, lang 변수 찾기
                lat_match = re.search(r"var\s+lat\s*=\s*['\"]([^'\"]+)['\"]", script_text)
                lang_match = re.search(r"var\s+lang\s*=\s*['\"]([^'\"]+)['\"]", script_text)
                
                if lat_match and lang_match:
                    detail_info['latitude'] = lat_match.group(1)
                    detail_info['longitude'] = lang_match.group(1)
                    break
            
            # 8. 좋아요 수, 공유 수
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
            
            # 9. Schema.org JSON-LD 데이터 추출
            schema_script = soup.find('script', type='application/ld+json', id='schema')
            if schema_script:
                try:
                    schema_data = json.loads(schema_script.string)
                    if 'itinerary' in schema_data and len(schema_data['itinerary']) > 0:
                        attraction = schema_data['itinerary'][0]
                        if 'address' in attraction:
                            addr = attraction['address']
                            detail_info['full_address'] = {
                                'streetAddress': addr.get('streetAddress', ''),
                                'addressLocality': addr.get('addressLocality', ''),
                                'addressRegion': addr.get('addressRegion', ''),
                                'postalCode': addr.get('postalCode', ''),
                                'addressCountry': addr.get('addressCountry', '')
                            }
                        if 'telephone' in attraction:
                            detail_info['telephone'] = attraction['telephone']
                        if 'image' in attraction:
                            detail_info['schema_images'] = attraction['image']
                except:
                    pass
            
            # 10. 축제 기간 (시작일/종료일)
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
            
            # 10. 축제 기간 (시작일/종료일)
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
            
            # 11. 제목
            title_elem = soup.select_one('h2#festival_head, #festival_head')
            if title_elem:
                detail_info['title'] = title_elem.get_text(strip=True)
            
            # 12. HTML 콘텐츠 생성 (festival_service의 함수 사용)
            try:
                from .festival_service import _build_festival_html
                html_content = _build_festival_html(detail_info, soup)
                if html_content:
                    detail_info['html_content'] = html_content
                    detail_info['content'] = html_content
            except Exception:
                # HTML 생성 실패해도 계속 진행
                pass
            
            return detail_info if detail_info else None
            
        except requests.exceptions.RequestException as e:
            return None
        except Exception as e:
            return None

