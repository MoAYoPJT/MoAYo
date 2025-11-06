-- ============================================
-- attachments 테이블 INSERT SQL (개별 INSERT 방식)
-- NULL을 반환하는 서브쿼리가 있어도 다른 행들은 삽입됩니다
-- ============================================

-- 성동구청: nttNo=353384
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=304050&bbsNo=183&nttNo=353384', 'MBN서울마라톤 교통통제 안내 전단지.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353384%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

-- 성동구청: nttNo=353369
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303978&bbsNo=183&nttNo=353369', '2025년 제14차 건축위원회 명단 （공개）.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353369%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303979&bbsNo=183&nttNo=353369', '2025년 제14차 건축위원회 심의안건（공개）.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353369%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

-- 성동구청: nttNo=353362
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303968&bbsNo=183&nttNo=353362', '붙임1. 2026년_상반기_성동문화재단_전시실_대관_공고.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353362%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303969&bbsNo=183&nttNo=353362', '붙임2. 성동문화재단（전시실_현황-도면_포함）.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353362%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303970&bbsNo=183&nttNo=353362', '붙임3. 2026_상반기_정기대관（포스터）.jpg', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353362%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

-- 성동구청: nttNo=353348
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303897&bbsNo=183&nttNo=353348', '서울런 포스터.jpg', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353348%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303898&bbsNo=183&nttNo=353348', '2025년 서울런 리플릿 앞면.png', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353348%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303899&bbsNo=183&nttNo=353348', '2025년 서울런 리플릿 뒷면.png', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353348%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

-- 성동구청: nttNo=353325
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303852&bbsNo=183&nttNo=353325', '2025년 제24차 전문위원회（굴토，해체） 심의안건.hwpx', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353325%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303853&bbsNo=183&nttNo=353325', '2025년 제24차 전문위원회（굴토，해체） 심의위원 명단（공개용）.hwpx', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353325%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

-- 성동구청: nttNo=353310
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303822&bbsNo=183&nttNo=353310', '2.jpg', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353310%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303864&bbsNo=183&nttNo=353310', '1080x1920, 성동이.jpg', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353310%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

-- 성동구청: nttNo=353308
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303813&bbsNo=183&nttNo=353308', '세계 영화 상영회 9회차.jpg', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353308%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

-- 성동구청: nttNo=353299
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303782&bbsNo=183&nttNo=353299', '2025 제3차 서울시 안심경광등 포스터 A4.jpg', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353299%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

-- 성동구청: nttNo=353278
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303704&bbsNo=183&nttNo=353278', '행사 포스터（행당시장 추수감사 사은대잔치）.JPG', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353278%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

-- 성동구청: nttNo=353259
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303665&bbsNo=183&nttNo=353259', '서울시 공동주택 품질점검단 품질점검 결과표.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353259%' AND LOWER(origin_url) LIKE '%sd.go.kr%' 
LIMIT 1;

-- 강남구청: /1076129/view.do
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/83720009-f698-4dd0-9098-0c564aa1b97e/download.do', '2026년 강남구 생활임금 고시문.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/1076129/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' 
LIMIT 1;

-- 강남구청: /1076127/view.do
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do', '2. 정기4차 수거등의 명령 공표문 (63개 업체)_수정.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/1076127/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/2/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do', '3. 1030(31조간)제품시장관리과， 아동용 섬유제품， 눈 마사지기 등 63개 제품 리콜명령_수정.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/1076127/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' 
LIMIT 1;

-- 강남구청: /1076122/view.do
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 01.jpg', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/2/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 02.jpg', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/3/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 03.jpg', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/4/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 04.jpg', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' 
LIMIT 1;

-- 강남구청: /1076117/view.do
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/3116e1b5-345c-43d4-8b65-17535a9e3d87/download.do', '[붙임] (제2025-733호) 일차의료 방문진료 수가 시범사업(의과， 한의) 참여기관 공모(안).hwpx', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/1076117/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/2/get/3116e1b5-345c-43d4-8b65-17535a9e3d87/download.do', '[붙임] 일차의료 방문진료 수가 시범사업 지침(2024.11.)_241111.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/1076117/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' 
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/3/get/3116e1b5-345c-43d4-8b65-17535a9e3d87/download.do', '[붙임] 일차의료 한의 방문진료 수가 시범사업 지침 개정(안)_241231.pdf', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/1076117/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' 
LIMIT 1;

-- 서울시청: /env/archives/565170
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://news.seoul.go.kr/env/files/2025/11/690c2194f00b03.16783273.xlsx', '690c2194f00b03.16783273.xlsx', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%/env/archives/565170%' AND LOWER(origin_url) LIKE '%seoul.go.kr%' 
LIMIT 1;

