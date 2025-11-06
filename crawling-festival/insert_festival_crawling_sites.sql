BEGIN;

-- 행사소식용 crawling_sites 등록
-- ON CONFLICT 처리를 위해 UNIQUE 제약 조건이 필요하지만, 
-- 현재 테이블 구조상 crawlsite_url이 UNIQUE가 아니므로 
-- 수동으로 중복 체크 후 INSERT

-- 강남구청 행사소식
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
SELECT 
    (SELECT id FROM source_sites WHERE name = '강남구청'),
    'https://www.gangnam.go.kr/board/B_000045/list.do?mid=ID05_040103',
    '강남구청 행사소식',
    true
WHERE NOT EXISTS (
    SELECT 1 FROM crawling_sites 
    WHERE crawlsite_url = 'https://www.gangnam.go.kr/board/B_000045/list.do?mid=ID05_040103'
);

-- 성동구청 행사소식
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
SELECT 
    (SELECT id FROM source_sites WHERE name = '성동구청'),
    'https://www.sd.go.kr/main/selectTnOnlineRceptListU.do?key=4169',
    '성동구청 행사소식',
    true
WHERE NOT EXISTS (
    SELECT 1 FROM crawling_sites 
    WHERE crawlsite_url = 'https://www.sd.go.kr/main/selectTnOnlineRceptListU.do?key=4169'
);

COMMIT;
