-- 서브쿼리가 실제로 값을 반환하는지 테스트

-- 1. 첫 번째 항목 테스트 (성동구청)
SELECT 
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353384%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1) AS announcement_id_353384;

-- 2. 강남구청 테스트
SELECT 
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%/1076129/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' LIMIT 1) AS announcement_id_gangnam;

-- 3. 서울시청 테스트
SELECT 
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%/env/archives/565170%' AND LOWER(origin_url) LIKE '%seoul.go.kr%' LIMIT 1) AS announcement_id_seoul;

-- 4. 개별 INSERT 테스트 (첫 번째 항목만)
INSERT INTO attachments (
    announcement_id,
    file_url,
    file_name,
    created_at
) VALUES
    ((SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353384%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1), 
     'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=304050&bbsNo=183&nttNo=353384', 
     'MBN서울마라톤 교통통제 안내 전단지.pdf', 
     CURRENT_TIMESTAMP);

-- 5. 삽입된 데이터 확인
SELECT * FROM attachments ORDER BY created_at DESC LIMIT 5;

