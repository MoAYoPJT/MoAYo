-- 각 서브쿼리가 NULL을 반환하는지 확인하는 쿼리

-- 성동구청 항목들 확인
SELECT 
    'nttNo=353384' AS pattern,
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353384%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1) AS announcement_id
UNION ALL
SELECT 
    'nttNo=353369',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353369%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'nttNo=353362',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353362%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'nttNo=353348',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353348%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'nttNo=353325',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353325%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'nttNo=353310',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353310%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'nttNo=353308',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353308%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'nttNo=353299',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353299%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'nttNo=353278',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353278%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'nttNo=353259',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%nttno=353259%' AND LOWER(origin_url) LIKE '%sd.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'gangnam /1076129/view.do',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%/1076129/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'gangnam /1076127/view.do',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%/1076127/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'gangnam /1076122/view.do',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'gangnam /1076117/view.do',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%/1076117/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%' LIMIT 1)
UNION ALL
SELECT 
    'seoul /env/archives/565170',
    (SELECT id FROM announcements WHERE LOWER(origin_url) LIKE '%/env/archives/565170%' AND LOWER(origin_url) LIKE '%seoul.go.kr%' LIMIT 1);

