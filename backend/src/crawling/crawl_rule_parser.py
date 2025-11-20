#!/usr/bin/env python3
"""
JSON 크롤링 규칙 해석 모듈
crawl_rule_json을 파싱하여 크롤링 로직에 적용
"""

import json
import re
import logging
from typing import Dict, List, Optional, Any
from urllib.parse import urljoin, urlparse, parse_qs, urlencode, urlunparse
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)


class CrawlRuleParser:
    """JSON 크롤링 규칙을 해석하고 적용하는 클래스"""

    def __init__(self, rule_json: Dict[str, Any]):
        """
        Args:
            rule_json: crawl_rule_json 딕셔너리
        """
        self.rule = rule_json
        self.list_rule = rule_json.get('list_page', {})
        self.detail_rule = rule_json.get('detail_page', {})
        self.site_specific = rule_json.get('site_specific', {})

    def should_apply_rule(self, office: str, url: str) -> bool:
        """
        사이트별 특수 규칙이 적용되는지 확인

        Args:
            office: 사이트 이름
            url: URL

        Returns:
            규칙 적용 여부
        """
        if not self.site_specific:
            return True

        # office_name_patterns 확인
        office_patterns = self.site_specific.get('office_name_patterns', [])
        if office_patterns:
            if not any(pattern in office for pattern in office_patterns):
                return False

        # url_patterns 확인
        url_patterns = self.site_specific.get('url_patterns', [])
        if url_patterns:
            if not any(pattern in url for pattern in url_patterns):
                return False

        return True

    def get_list_rule(self) -> Dict[str, Any]:
        """목록 페이지 규칙 반환 (오버라이드 적용)"""
        rule = self.list_rule.copy()

        # site_specific 오버라이드 적용
        if self.site_specific and 'overrides' in self.site_specific:
            overrides = self.site_specific['overrides'].get('list_page', {})
            if overrides:
                # 깊은 병합
                rule = self._deep_merge(rule, overrides)

        return rule

    def get_detail_rule(self) -> Dict[str, Any]:
        """상세 페이지 규칙 반환 (오버라이드 적용)"""
        rule = self.detail_rule.copy()

        # site_specific 오버라이드 적용
        if self.site_specific and 'overrides' in self.site_specific:
            overrides = self.site_specific['overrides'].get('detail_page', {})
            if overrides:
                # 깊은 병합
                rule = self._deep_merge(rule, overrides)

        return rule

    def _deep_merge(self, base: Dict, override: Dict) -> Dict:
        """딕셔너리 깊은 병합"""
        result = base.copy()
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value
        return result

    # ========== 목록 페이지 추출 메서드 ==========

    def extract_list_items(self, soup: BeautifulSoup, base_url: str) -> List[Dict[str, str]]:
        """
        목록 페이지에서 항목 추출

        Args:
            soup: BeautifulSoup 객체
            base_url: 기본 URL

        Returns:
            추출된 항목 리스트 [{'title': ..., 'date': ..., 'url': ...}, ...]
        """
        list_rule = self.get_list_rule()
        structure_type = list_rule.get('structure_type', 'table')

        if structure_type == 'list':
            return self._extract_list_structure(soup, base_url, list_rule)
        elif structure_type == 'table':
            return self._extract_table_structure(soup, base_url, list_rule)
        else:
            logger.warning(f"Unknown structure_type: {structure_type}")
            return []

    def _extract_list_structure(self, soup: BeautifulSoup, base_url: str, rule: Dict) -> List[Dict[str, str]]:
        """리스트 구조에서 추출"""
        items = []
        container_selector = rule.get('container_selector', '')
        item_selector = rule.get('item_selector', '')

        if not container_selector or not item_selector:
            return items

        container = soup.select_one(container_selector)
        if not container:
            return items

        item_elements = container.select(item_selector)

        for item in item_elements:
            title = self._extract_title(item, rule.get('title', {}))
            date = self._extract_date(item, rule.get('date', {}))
            url = self._extract_url(item, rule.get('url', {}), base_url)

            if title and url:
                items.append({
                    'title': title,
                    'date': date,
                    'url': url
                })

        return items

    def _extract_table_structure(self, soup: BeautifulSoup, base_url: str, rule: Dict) -> List[Dict[str, str]]:
        """테이블 구조에서 추출"""
        items = []
        container_selector = rule.get('container_selector', 'table')
        item_selector = rule.get('item_selector', 'tbody tr')

        container = soup.select_one(container_selector)
        if not container:
            return items

        # tbody가 없으면 container 자체가 tbody
        tbody = container.find('tbody') if container.name == 'table' else container
        if not tbody:
            tbody = container

        rows = tbody.select(item_selector)
        special_handling = rule.get('special_handling', {})
        skip_rows = special_handling.get('skip_rows', 0)
        min_td_count = special_handling.get('min_td_count', 0)

        for idx, row in enumerate(rows):
            if idx < skip_rows:
                continue

            tds = row.find_all('td')
            if len(tds) < min_td_count:
                continue

            title = self._extract_title(row, rule.get('title', {}))
            date = self._extract_date(row, rule.get('date', {}))
            url = self._extract_url(row, rule.get('url', {}), base_url)

            if title and url:
                items.append({
                    'title': title,
                    'date': date,
                    'url': url
                })

        return items

    def _extract_title(self, element: BeautifulSoup, rule: Dict) -> str:
        """제목 추출"""
        selector = rule.get('selector', '')
        attribute = rule.get('attribute', 'text')
        td_index = rule.get('td_index')
        clean_patterns = rule.get('clean_patterns', [])

        if not selector:
            return ''

        # 테이블 구조이고 td_index가 있으면 td에서 추출
        if td_index is not None:
            tds = element.find_all('td')
            if td_index >= 0 and td_index < len(tds):
                element = tds[td_index]
            elif td_index == -1 and len(tds) > 0:
                element = tds[-1]
            else:
                return ''

        # 선택자로 요소 찾기
        target = element.select_one(selector) if selector else element

        if not target:
            return ''

        # 속성에 따라 추출
        if attribute == 'text':
            title = target.get_text(strip=True)
        else:
            title = target.get(attribute, '')

        # clean_patterns 적용
        for pattern in clean_patterns:
            title = re.sub(rf'\s*{re.escape(pattern)}\s*$', '', title, flags=re.IGNORECASE)

        return title.strip()

    def _extract_date(self, element: BeautifulSoup, rule: Dict) -> str:
        """날짜 추출"""
        selector = rule.get('selector', '')
        attribute = rule.get('attribute', 'text')
        td_index = rule.get('td_index')
        remove_tags = rule.get('remove_tags', [])
        extract_pattern = rule.get('extract_pattern')

        if not selector:
            return ''

        # 테이블 구조이고 td_index가 있으면 td에서 추출
        if td_index is not None:
            tds = element.find_all('td')
            if td_index >= 0 and td_index < len(tds):
                element = tds[td_index]
            elif td_index == -1 and len(tds) > 0:
                element = tds[-1]
            else:
                return ''

        # 선택자로 요소 찾기
        target = element.select_one(selector) if selector else element

        if not target:
            return ''

        # remove_tags 적용
        target_copy = BeautifulSoup(str(target), 'lxml')
        for tag_name in remove_tags:
            for tag in target_copy.find_all(tag_name):
                tag.decompose()

        # 속성에 따라 추출
        if attribute == 'text':
            date = target_copy.get_text(strip=True)
        else:
            date = target.get(attribute, '')

        # extract_pattern 적용
        if extract_pattern:
            match = re.search(extract_pattern, date)
            if match:
                date = match.group(1) if match.groups() else match.group(0)

        return date.strip()

    def _extract_url(self, element: BeautifulSoup, rule: Dict, base_url: str) -> str:
        """URL 추출"""
        selector = rule.get('selector', '')
        attribute = rule.get('attribute', 'href')
        td_index = rule.get('td_index')
        is_absolute = rule.get('is_absolute', False)

        if not selector:
            return ''

        # 테이블 구조이고 td_index가 있으면 td에서 추출
        if td_index is not None:
            tds = element.find_all('td')
            if td_index >= 0 and td_index < len(tds):
                element = tds[td_index]
            elif td_index == -1 and len(tds) > 0:
                element = tds[-1]
            else:
                return ''

        # 선택자로 요소 찾기
        target = element.select_one(selector) if selector else element

        if not target:
            return ''

        # 속성에 따라 추출
        url = target.get(attribute, '')

        if not url:
            return ''

        # 절대 URL 변환
        if not is_absolute and url:
            url = urljoin(base_url, url)

        return url

    def find_next_page_url(self, soup: BeautifulSoup, current_url: str, office: str) -> Optional[str]:
        """
        다음 페이지 URL 찾기

        Args:
            soup: 현재 페이지 BeautifulSoup 객체
            current_url: 현재 페이지 URL
            office: 사이트 이름

        Returns:
            다음 페이지 URL 또는 None
        """
        list_rule = self.get_list_rule()
        pagination = list_rule.get('pagination', {})
        pagination_type = pagination.get('type', 'url_param')

        if pagination_type == 'url_param':
            return self._find_next_page_url_param(soup, current_url, pagination)
        elif pagination_type == 'link':
            return self._find_next_page_link(soup, current_url, pagination)
        elif pagination_type == 'javascript':
            return self._find_next_page_javascript(soup, current_url, pagination, office)
        else:
            return None

    def _find_next_page_url_param(self, soup: BeautifulSoup, current_url: str, pagination: Dict) -> Optional[str]:
        """URL 파라미터 방식 페이지네이션"""
        param_name = pagination.get('param_name', 'page')
        max_pages = pagination.get('max_pages', 5)

        parsed = urlparse(current_url)
        query_params = parse_qs(parsed.query)

        # 현재 페이지 번호 찾기
        current_page = 1
        if param_name in query_params:
            try:
                current_page = int(query_params[param_name][0])
            except (ValueError, IndexError):
                pass

        next_page = current_page + 1
        if max_pages and next_page > max_pages:
            logger.debug(f"최대 페이지 수({max_pages})를 초과하여 다음 페이지를 생성할 수 없습니다 (현재: {current_page})")
            return None

        # 다음 페이지 URL 생성 (기존 파라미터 유지)
        new_params = query_params.copy()
        new_params[param_name] = [str(next_page)]
        new_query = urlencode(new_params, doseq=True)
        new_url = urlunparse(parsed._replace(query=new_query))

        logger.debug(f"URL 파라미터 방식: page {current_page} -> {next_page} (URL: {new_url})")
        return new_url

    def _find_next_page_link(self, soup: BeautifulSoup, current_url: str, pagination: Dict) -> Optional[str]:
        """링크 방식 페이지네이션"""
        next_link_selector = pagination.get('next_link_selector', '')
        param_name = pagination.get('param_name', 'pageIndex')
        max_pages = pagination.get('max_pages', 5)

        if not next_link_selector:
            return None

        # 현재 페이지 번호 찾기
        parsed = urlparse(current_url)
        query_params = parse_qs(parsed.query)
        current_page = 1
        if param_name in query_params:
            try:
                current_page = int(query_params[param_name][0])
                logger.info(f"현재 페이지 (URL 파라미터): {current_page}")
            except (ValueError, IndexError):
                pass

        # 다음 페이지 링크 찾기
        next_link = soup.select_one(next_link_selector)
        if next_link:
            href = next_link.get('href', '')
            if href:
                next_url = urljoin(current_url, href)
                # 다음 페이지 번호 확인
                next_parsed = urlparse(next_url)
                next_query_params = parse_qs(next_parsed.query)
                if param_name in next_query_params:
                    try:
                        next_page = int(next_query_params[param_name][0])
                        logger.info(f"다음 페이지 링크에서 페이지 번호 추출: {next_page} (현재: {current_page})")
                        if next_page > current_page and (not max_pages or next_page <= max_pages):
                            logger.info(f"✅ 다음 페이지 링크 찾음: page {current_page} -> {next_page}")
                            return next_url
                        elif next_page <= current_page:
                            logger.warning(f"⚠️ 다음 페이지 번호({next_page})가 현재 페이지({current_page})보다 작거나 같습니다")
                    except (ValueError, IndexError):
                        pass
                else:
                    logger.warning(f"⚠️ 다음 페이지 URL에서 {param_name} 파라미터를 찾을 수 없습니다: {next_url}")
                # 페이지 번호를 확인할 수 없으면 그냥 반환
                logger.info(f"다음 페이지 URL 반환 (페이지 번호 확인 불가): {next_url}")
                return next_url
        else:
            logger.warning(f"⚠️ 다음 페이지 링크를 찾을 수 없습니다 (selector: {next_link_selector})")

        # next_link_selector로 찾지 못했으면, 현재 페이지 + 1로 시도 (fallback)
        next_page = current_page + 1
        if not max_pages or next_page <= max_pages:
            new_params = query_params.copy()
            new_params[param_name] = [str(next_page)]
            new_query = urlencode(new_params, doseq=True)
            next_url = urlunparse(parsed._replace(query=new_query))
            logger.debug(f"다음 페이지 생성 (fallback): page {current_page} -> {next_page}")
            return next_url

        return None

    def _find_next_page_javascript(self, soup: BeautifulSoup, current_url: str, pagination: Dict, office: str) -> Optional[str]:
        """JavaScript 함수 방식 페이지네이션"""
        js_functions = pagination.get('javascript_functions', {})
        parsed = urlparse(current_url)
        query_params = parse_qs(parsed.query)

        logger.info(f"[{office}] JavaScript 페이지네이션 처리 시작: {current_url}")

        # selectPage_func 처리
        if 'selectPage_func' in js_functions:
            func_config = js_functions['selectPage_func']
            pattern = func_config.get('pattern', r'selectPage_func\((\d+)\)')
            param_name = func_config.get('param_name', 'page')
            next_button_selector = func_config.get('next_button_selector', '')

            # 현재 페이지 번호 찾기 (여러 방법 시도)
            current_page = 1

            # 1. URL 파라미터에서 찾기
            if param_name in query_params:
                try:
                    current_page = int(query_params[param_name][0])
                    logger.info(f"[{office}] 현재 페이지 (URL 파라미터): {current_page}")
                except (ValueError, IndexError):
                    pass

            # 2. HTML에서 현재 페이지 찾기 (class="on" 또는 active 클래스)
            # pagination에서 active/on 클래스를 가진 링크 찾기
            active_link = soup.select_one('.pagination li.active a, .pagination li a.on, .pagination a.on')
            if active_link:
                onclick = active_link.get('onclick', '')
                match = re.search(pattern, onclick)
                if match:
                    active_page = int(match.group(1))
                    if active_page > current_page:
                        current_page = active_page
                        logger.info(f"[{office}] 현재 페이지 찾음 (active/on 클래스): page {current_page}")

            # 3. pagination에서 숫자 링크들을 확인하여 현재 페이지 찾기
            if current_page == 1:
                onclick_selector = func_config.get('onclick_selector', 'ul.pagination a[onclick*="selectPage_func"]')
                if onclick_selector:
                    links = soup.select(onclick_selector)
                    page_numbers = []
                    for link in links:
                        onclick = link.get('onclick', '')
                        match = re.search(pattern, onclick)
                        if match:
                            page_num = int(match.group(1))
                            page_numbers.append(page_num)
                    if page_numbers:
                        # active 클래스가 있는 링크 찾기
                        for link in links:
                            parent_li = link.find_parent('li')
                            if parent_li and ('active' in parent_li.get('class', []) or 'on' in link.get('class', [])):
                                onclick = link.get('onclick', '')
                                match = re.search(pattern, onclick)
                                if match:
                                    current_page = int(match.group(1))
                                    logger.info(f"[{office}] 현재 페이지 찾음 (active li): page {current_page}")
                                    break

                        # active를 찾지 못했으면 가장 작은 페이지 번호로 추정
                        if current_page == 1:
                            current_page = min(page_numbers)
                            logger.info(f"[{office}] 현재 페이지 추정 (최소 페이지 번호): page {current_page}")

            # 다음 버튼 찾기 (next_button_selector 사용)
            if next_button_selector:
                next_button = soup.select_one(next_button_selector)
                if next_button:
                    parent_link = next_button.find_parent('a')
                    if parent_link:
                        onclick = parent_link.get('onclick', '')
                        match = re.search(pattern, onclick)
                        if match:
                            target_page = int(match.group(1))
                            # 현재 페이지보다 큰 페이지인지 확인
                            logger.info(f"[{office}] 다음 버튼에서 페이지 번호 추출: {target_page} (현재: {current_page})")
                            if target_page > current_page:
                                new_params = query_params.copy()
                                new_params[param_name] = [str(target_page)]
                                new_query = urlencode(new_params, doseq=True)
                                next_url = urlunparse(parsed._replace(query=new_query))
                                logger.info(f"[{office}] ✅ 다음 페이지 찾음 (next_button): page {current_page} -> {target_page}")
                                return next_url
                            else:
                                logger.warning(f"[{office}] ⚠️ 다음 버튼 페이지 번호({target_page})가 현재 페이지({current_page})보다 작거나 같습니다")

            # onclick 속성을 가진 링크 찾기 (현재 페이지보다 큰 페이지 찾기)
            onclick_selector = func_config.get('onclick_selector', '')
            if onclick_selector:
                links = soup.select(onclick_selector)
                # 현재 페이지보다 큰 페이지 번호들을 찾아서 가장 작은 것 선택
                next_pages = []
                for link in links:
                    onclick = link.get('onclick', '')
                    match = re.search(pattern, onclick)
                    if match:
                        target_page = int(match.group(1))
                        # 현재 페이지보다 큰 페이지인지 확인
                        if target_page > current_page:
                            next_pages.append(target_page)

                if next_pages:
                    # 가장 작은 다음 페이지 선택
                    next_page = min(next_pages)
                    logger.info(f"[{office}] onclick 링크에서 다음 페이지 찾음: {next_page} (현재: {current_page})")
                    new_params = query_params.copy()
                    new_params[param_name] = [str(next_page)]
                    new_query = urlencode(new_params, doseq=True)
                    next_url = urlunparse(parsed._replace(query=new_query))
                    logger.info(f"[{office}] ✅ 다음 페이지 찾음 (onclick_selector): page {current_page} -> {next_page}")
                    return next_url
                else:
                    logger.warning(f"[{office}] ⚠️ onclick 링크에서 현재 페이지({current_page})보다 큰 페이지를 찾을 수 없습니다")

            # 위 방법으로 찾지 못했으면 현재 페이지 + 1로 시도
            next_page = current_page + 1
            max_pages = pagination.get('max_pages', 5)
            if not max_pages or next_page <= max_pages:
                new_params = query_params.copy()
                new_params[param_name] = [str(next_page)]
                new_query = urlencode(new_params, doseq=True)
                next_url = urlunparse(parsed._replace(query=new_query))
                logger.info(f"[{office}] ⚠️ 다음 페이지 생성 (fallback, 자동 증가): page {current_page} -> {next_page}")
                return next_url
            else:
                logger.warning(f"[{office}] ⚠️ 최대 페이지 수({max_pages})를 초과하여 다음 페이지를 생성할 수 없습니다 (현재: {current_page})")

        # fnPagingMove 처리
        if 'fnPagingMove' in js_functions:
            func_config = js_functions['fnPagingMove']
            pattern = func_config.get('pattern', r'fnPagingMove\((\d+)\)')
            param_name = func_config.get('param_name', 'fetchStart')

            # 현재 페이지 번호 찾기
            current_page = 1
            if param_name in query_params:
                try:
                    current_page = int(query_params[param_name][0])
                except (ValueError, IndexError):
                    pass

            next_page = current_page + 1

            # JavaScript 함수를 사용하는 링크 찾기
            for link in soup.find_all('a', href=True):
                href = link.get('href', '')
                if href.startswith('javascript:'):
                    match = re.search(pattern, href)
                    if match:
                        target_page = int(match.group(1))
                        if target_page == next_page:
                            new_params = query_params.copy()
                            new_params[param_name] = [str(target_page)]
                            new_query = urlencode(new_params, doseq=True)
                            return urlunparse(parsed._replace(query=new_query))

        return None

    # ========== 상세 페이지 추출 메서드 ==========

    def extract_content_container(self, soup: BeautifulSoup) -> Optional[BeautifulSoup]:
        """
        본문 컨테이너 추출

        Args:
            soup: BeautifulSoup 객체

        Returns:
            본문 컨테이너 요소 또는 None
        """
        detail_rule = self.get_detail_rule()
        content_container = detail_rule.get('content_container', {})
        selectors = content_container.get('selectors', [])
        fallback_strategy = content_container.get('fallback_strategy', 'largest_text')

        # 우선순위대로 선택자 시도
        for selector in selectors:
            element = soup.select_one(selector)
            if element:
                logger.debug(f"본문 컨테이너 찾음: {selector}")
                return element

        # Fallback 전략
        if fallback_strategy == 'largest_text':
            # 가장 큰 텍스트 블록 찾기
            text_elements = soup.find_all('div', class_=lambda x: x and ('content' in str(x).lower() or 'article' in str(x).lower()))
            if text_elements:
                text_elements.sort(key=lambda x: len(x.get_text()), reverse=True)
                return text_elements[0]

        return None

    def extract_title(self, soup: BeautifulSoup) -> Optional[str]:
        """제목 추출"""
        detail_rule = self.get_detail_rule()
        title_rule = detail_rule.get('title', {})
        selector = title_rule.get('selector', '')
        attribute = title_rule.get('attribute', 'text')

        if not selector:
            return None

        # 여러 선택자를 쉼표로 구분하여 순차적으로 시도
        selectors = [s.strip() for s in selector.split(',')]

        for sel in selectors:
            element = soup.select_one(sel)
            if element:
                # meta 태그는 content 속성 사용
                if element.name == 'meta':
                    title = element.get('content', '')
                elif attribute == 'text':
                    title = element.get_text(strip=True)
                else:
                    title = element.get(attribute, '')

                if title:
                    # title 태그에서 " < 복지 < 서울특별시" 같은 부분 제거
                    if element.name == 'title' and ' < ' in title:
                        title = title.split(' < ')[0].strip()
                    return title

        return None

    def extract_posted_at(self, soup: BeautifulSoup) -> Optional[str]:
        """작성일 추출"""
        detail_rule = self.get_detail_rule()
        posted_at_rule = detail_rule.get('posted_at', {})
        selector = posted_at_rule.get('selector', '')
        attribute = posted_at_rule.get('attribute', 'text')
        extract_pattern = posted_at_rule.get('extract_pattern')

        if not selector:
            return None

        # 여러 선택자를 쉼표로 구분하여 순차적으로 시도
        selectors = [s.strip() for s in selector.split(',')]

        for sel in selectors:
            element = soup.select_one(sel)
            if element:
                if attribute == 'text':
                    date = element.get_text(strip=True)
                elif attribute == 'datetime':
                    date = element.get('datetime', '')
                else:
                    date = element.get(attribute, '')

                if date:
                    # extract_pattern 적용
                    if extract_pattern:
                        match = re.search(extract_pattern, date)
                        if match:
                            date = match.group(1) if match.groups() else match.group(0)

                    if date:
                        return date.strip()

        return None

    def extract_content(self, content_element: BeautifulSoup, base_url: str = None) -> tuple[Optional[str], Optional[str]]:
        """
        본문 추출 (텍스트와 HTML)

        Args:
            content_element: 본문 컨테이너 요소
            base_url: 기본 URL (상대경로를 절대경로로 변환할 때 사용)

        Returns:
            (text_content, html_content) 튜플
        """
        detail_rule = self.get_detail_rule()
        content_rule = detail_rule.get('content', {})
        content_type = content_rule.get('type', 'tag')
        include_html = content_rule.get('include_html', False)
        exclude_selectors = content_rule.get('exclude_selectors', [])
        comment_config = (
            content_rule.get('comment')
            or content_rule.get('comment_block')
            or {}
        )

        # comment 타입 처리 (예: <!-- wp본문시작 --> ... <!-- wp본문끝 -->)
        if content_type == 'comment':
            # comment 타입일 때는 selector 무시하고 전체 HTML에서 주석 찾기
            start_marker = comment_config.get('start')
            end_marker = comment_config.get('end')

            if start_marker and end_marker:
                # content_element의 전체 HTML 문자열에서 주석 찾기
                content_html = str(content_element)
                start_idx = content_html.find(start_marker)
                end_idx = (
                    content_html.find(end_marker, start_idx + len(start_marker))
                    if start_idx != -1 else -1
                )

                if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
                    # start와 end 주석 사이의 HTML만 추출
                    inner_html = content_html[start_idx + len(start_marker):end_idx]
                    fragment = BeautifulSoup(inner_html, 'lxml')
                    # body 태그가 생성되는 경우 body 내부를 사용
                    content_element = fragment.body if fragment.body else fragment
                else:
                    logger.warning("주석 기반 본문 추출에 필요한 마커를 찾지 못했습니다.")
                    return None, None
            else:
                logger.warning("주석 기반 본문 추출에 필요한 설정이 부족합니다 (start, end 필요).")
                return None, None
        else:
            # tag 타입일 때는 기존 방식대로 selector 사용
            selector = content_rule.get('selector', '')
            if selector:
                target = content_element.select_one(selector)
                if target:
                    content_element = target

        # exclude_selectors 제거 (comment 타입일 때는 무시)
        if content_type != 'comment':
            for exclude_selector in exclude_selectors:
                for elem in content_element.select(exclude_selector):
                    elem.decompose()

        # 텍스트 추출
        text_content = content_element.get_text(separator='\n', strip=True)

        # HTML 추출
        html_content = None
        if include_html:
            # base_url이 있으면 상대경로를 절대경로로 변환
            if base_url:
                # content_element의 복사본 생성 (원본 변경 방지)
                content_copy = BeautifulSoup(str(content_element), 'lxml')

                # 아이콘/플러그인 이미지 제외 패턴
                icon_plugin_patterns = [
                    '/images/ico/',
                    '/plugins/',
                    'icon-',
                    'opentype',
                    'img_opentype',
                    '/wp-content/plugins/',
                    '/wp-content/themes/',
                    '/mobile-themes/',
                ]

                # img 태그의 src 속성 절대경로 변환 및 아이콘/플러그인 이미지 제거
                for img in content_copy.find_all('img'):
                    src = img.get('src', '')
                    if not src:
                        continue

                    # 절대경로 변환
                    if not src.startswith(('http://', 'https://', 'data:', 'javascript:')):
                        src = urljoin(base_url, src)
                        img['src'] = src

                    # 아이콘/플러그인 이미지 제거
                    src_lower = src.lower()
                    if any(pattern in src_lower for pattern in icon_plugin_patterns):
                        img.decompose()
                        continue

                # a 태그의 href 속성 절대경로 변환
                for link in content_copy.find_all('a'):
                    href = link.get('href', '')
                    if href and not href.startswith(('http://', 'https://', 'javascript:', 'mailto:', 'tel:', '#')):
                        link['href'] = urljoin(base_url, href)

                # source 태그의 src 속성 절대경로 변환
                for source in content_copy.find_all('source'):
                    src = source.get('src', '')
                    if src and not src.startswith(('http://', 'https://', 'data:')):
                        source['src'] = urljoin(base_url, src)

                # video, audio 태그의 src 속성 절대경로 변환
                for media in content_copy.find_all(['video', 'audio']):
                    src = media.get('src', '')
                    if src and not src.startswith(('http://', 'https://', 'data:')):
                        media['src'] = urljoin(base_url, src)
                    # poster 속성도 변환 (video 태그)
                    poster = media.get('poster', '')
                    if poster and not poster.startswith(('http://', 'https://', 'data:')):
                        media['poster'] = urljoin(base_url, poster)

                html_content = str(content_copy)
            else:
                html_content = str(content_element)

        return text_content, html_content

    def extract_attachments(self, soup: BeautifulSoup, base_url: str) -> List[Dict[str, str]]:
        """
        첨부파일 추출

        Args:
            soup: BeautifulSoup 객체
            base_url: 기본 URL

        Returns:
            첨부파일 리스트 [{'filename': ..., 'url': ...}, ...]
        """
        import os
        detail_rule = self.get_detail_rule()
        attachments_rule = detail_rule.get('attachments', {})
        container_selector = attachments_rule.get('container_selector')
        link_selector = attachments_rule.get('link_selector', '')
        filename_selector = attachments_rule.get('filename_selector', '')
        exclude_selectors = attachments_rule.get('exclude_selectors', [])
        file_extensions = attachments_rule.get('file_extensions', [])

        # 검색 범위 결정
        search_element = soup
        if container_selector:
            container = soup.select_one(container_selector)
            if container:
                search_element = container

        attachments = []
        links = search_element.select(link_selector) if link_selector else []

        for link in links:
            href = link.get('href', '')
            if not href:
                continue

            # exclude_selectors 확인
            should_exclude = False
            for exclude_selector in exclude_selectors:
                if link.select_one(exclude_selector):
                    should_exclude = True
                    break
            if should_exclude:
                continue

            # 파일 확장자 확인
            href_lower = href.lower()
            is_attachment = any(href_lower.endswith(ext) for ext in file_extensions) or 'download' in href_lower
            if not is_attachment:
                continue

            # 파일명 추출
            filename = None
            if filename_selector:
                filename_elem = link.select_one(filename_selector)
                if filename_elem:
                    filename = filename_elem.get_text(strip=True)

            if not filename:
                filename = link.get_text(strip=True)

            if not filename:
                filename = os.path.basename(href) or "attachment"

            # URL 절대화
            file_url = urljoin(base_url, href)

            attachments.append({
                'filename': filename,
                'url': file_url
            })

        return attachments

    def extract_images(self, soup: BeautifulSoup, base_url: str) -> List[str]:
        """
        이미지 URL 추출

        Args:
            soup: BeautifulSoup 객체
            base_url: 기본 URL

        Returns:
            이미지 URL 리스트
        """
        detail_rule = self.get_detail_rule()
        images_rule = detail_rule.get('images', {})
        selector = images_rule.get('selector', 'img')
        src_attribute = images_rule.get('src_attribute', 'src')
        exclude_selectors = images_rule.get('exclude_selectors', [])
        skip_keywords = images_rule.get('skip_keywords', [])

        images = []
        img_elements = soup.select(selector)

        for img in img_elements:
            # exclude_selectors 확인
            should_exclude = False
            for exclude_selector in exclude_selectors:
                if img.select_one(exclude_selector) or (exclude_selector.startswith('img[') and img.get(exclude_selector.split('[')[1].split(']')[0])):
                    should_exclude = True
                    break
            if should_exclude:
                continue

            # skip_keywords 확인
            alt = img.get('alt', '').lower()
            src = img.get(src_attribute, '').lower()
            if any(keyword.lower() in alt or keyword.lower() in src for keyword in skip_keywords):
                continue

            img_url = img.get(src_attribute, '')
            if img_url:
                img_url = urljoin(base_url, img_url)
                images.append(img_url)

        return images

