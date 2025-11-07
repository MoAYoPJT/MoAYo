-- ============================================
-- attachments 테이블 INSERT SQL
-- file_type과 local_path는 제외
-- announcements 테이블의 origin_url과 매칭하여 생성
-- ============================================

-- 1. announcements 테이블 조회 (origin_url 기준)
SELECT 
    id,
    origin_url,
    title
FROM announcements
ORDER BY id;


-- 2. attachments INSERT SQL
-- announcement_id는 file_url의 패턴을 분석하여 announcements 테이블의 origin_url과 매칭합니다.
-- INSERT ... SELECT 방식으로 변경하여 NULL 문제를 방지합니다.

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=647&&sc3=&key=4871
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/cmm/downloadCmmAtchmnfl.do?fileNo=59972&fileId=YWYWOC5ST2MX6FUQBJEB2YXESWIW3SCKEYDXM5U7FM6OSNAGK67QIC2DSK6TZYUUVXPEB7DLEQNHTJT5LACSD2MNKOMWQQNQWELEJMUIFZVFMCPWOL4H4AMHKTBGRZTM_AILO', '（붙임1） 지원대상 시험현황.hwp', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%progrmno=647%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/cmm/downloadCmmAtchmnfl.do?fileNo=59972&fileId=YWYWOC5ST2MX6FUQBJEB2YXESWIW3SCKEYDXM5U7FM6OSNAGK67QIC2DSK6TZYUUVXPEB7DLEQNHTJT5LACSD2MNKOMWQQNQWELEJMUIFZVFMCPWOL4H4AMHKTBGRZTM_AILO'
  )
LIMIT 1;

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070928/view.do?mid=ID05_040103
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/10/30/3c46222e-5206-4a54-aac8-b910118b4825.jpg', '3c46222e-5206-4a54-aac8-b910118b4825.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1070928/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/10/30/3c46222e-5206-4a54-aac8-b910118b4825.jpg'
  )
LIMIT 1;

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070926/view.do?mid=ID05_040103
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/10/24/6536ccb3-1c71-448f-ac17-1842f49468a3.jpeg', '6536ccb3-1c71-448f-ac17-1842f49468a3.jpeg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1070926/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/10/24/6536ccb3-1c71-448f-ac17-1842f49468a3.jpeg'
  )
LIMIT 1;

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070925/view.do?mid=ID05_040103
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/10/24/7d2721f2-67ea-4b7f-8a63-668cdf04152e.png', '7d2721f2-67ea-4b7f-8a63-668cdf04152e.png', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1070925/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/10/24/7d2721f2-67ea-4b7f-8a63-668cdf04152e.png'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/10/24/c5bade91-dc20-4547-be35-b27bccbd5152.png', 'c5bade91-dc20-4547-be35-b27bccbd5152.png', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1070925/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/10/24/c5bade91-dc20-4547-be35-b27bccbd5152.png'
  )
LIMIT 1;

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070927/view.do?mid=ID05_040103
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/10/24/10bf3460-e544-43ec-8469-fc11852d3b1d.jpg', '10bf3460-e544-43ec-8469-fc11852d3b1d.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1070927/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/10/24/10bf3460-e544-43ec-8469-fc11852d3b1d.jpg'
  )
LIMIT 1;

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070924/view.do?mid=ID05_040103
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/file/1/get/29ede158-e957-44d9-842b-0db78aa4ce21/download.do', '2025년 하반기 테헤란밸리 고용노동대학(제22기) 신청서.hwp', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1070924/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/file/1/get/29ede158-e957-44d9-842b-0db78aa4ce21/download.do'
  )
LIMIT 1;

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070921/view.do?mid=ID05_040103
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/09/30/71a8753b-15c7-495f-888d-650d502d5747.jpg', '71a8753b-15c7-495f-888d-650d502d5747.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1070921/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/09/30/71a8753b-15c7-495f-888d-650d502d5747.jpg'
  )
LIMIT 1;

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070919/view.do?mid=ID05_040103
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/09/17/90729bc0-5bf6-49f3-834c-9a2677b255b2.png', '90729bc0-5bf6-49f3-834c-9a2677b255b2.png', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1070919/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/09/17/90729bc0-5bf6-49f3-834c-9a2677b255b2.png'
  )
LIMIT 1;


-- ============================================
-- 참고:
-- 1. 총 9개의 attachments 데이터를 생성했습니다.
-- 2. announcement_id는 서브쿼리로 동적으로 매칭됩니다.
-- 3. 매칭 실패 시 NULL이 반환될 수 있습니다 (정상 동작).
-- 4. file_type과 local_path는 제외되었습니다.
-- ============================================