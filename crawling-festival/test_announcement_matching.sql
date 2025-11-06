-- 서브쿼리가 실제로 값을 반환하는지 테스트하는 쿼리

-- 1. announcements 테이블에 해당 origin_url이 있는지 확인
SELECT 
    id,
    origin_url,
    title
FROM announcements
WHERE origin_url LIKE '%nttNo=353384%' AND origin_url LIKE '%www.sd.go.kr%'
LIMIT 5;

-- 2. 서브쿼리 테스트 (첫 번째 항목)
SELECT 
    (SELECT id FROM announcements WHERE origin_url LIKE '%nttNo=353384%' AND origin_url LIKE '%www.sd.go.kr%' LIMIT 1) AS announcement_id_353384,
    (SELECT id FROM announcements WHERE origin_url LIKE '%nttNo=353369%' AND origin_url LIKE '%www.sd.go.kr%' LIMIT 1) AS announcement_id_353369,
    (SELECT id FROM announcements WHERE origin_url LIKE '%nttNo=353362%' AND origin_url LIKE '%www.sd.go.kr%' LIMIT 1) AS announcement_id_353362,
    (SELECT id FROM announcements WHERE origin_url LIKE '%nttNo=353348%' AND origin_url LIKE '%www.sd.go.kr%' LIMIT 1) AS announcement_id_353348;

-- 3. announcements 테이블에 몇 개의 항목이 있는지 확인
SELECT COUNT(*) AS total_announcements FROM announcements;

-- 4. 성동구청 관련 announcements 확인 (더 넓은 범위)
SELECT 
    id,
    origin_url,
    title
FROM announcements
WHERE origin_url LIKE '%sd.go.kr%'  -- www 없이도 검색
ORDER BY id
LIMIT 10;

-- 5. 전체 announcements 확인 (데이터가 있는지)
SELECT 
    id,
    origin_url,
    title
FROM announcements
ORDER BY id
LIMIT 10;

-- 6. announcements 테이블에 데이터가 있는지 확인
SELECT COUNT(*) AS total_count FROM announcements;

-- 7. origin_url에 'nttNo'가 포함된 항목 확인
SELECT 
    id,
    origin_url,
    title
FROM announcements
WHERE origin_url LIKE '%nttNo%'
ORDER BY id
LIMIT 10;

-- 8. www.sd.go.kr 검색 (대소문자 무시)
SELECT 
    id,
    origin_url,
    title
FROM announcements
WHERE LOWER(origin_url) LIKE '%www.sd.go.kr%'
ORDER BY id
LIMIT 10;

-- 9. 실제 origin_url의 시작 부분 확인 (처음 100자만)
SELECT 
    id,
    LEFT(origin_url, 100) AS url_start,
    title
FROM announcements
ORDER BY id
LIMIT 10;

