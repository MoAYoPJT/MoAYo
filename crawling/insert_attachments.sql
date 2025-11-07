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

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353392&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=304072&bbsNo=183&nttNo=353392', '20251030_서울시안심벨 홍보 포스터4.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353392%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=304072&bbsNo=183&nttNo=353392'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353384&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=304050&bbsNo=183&nttNo=353384', 'MBN서울마라톤 교통통제 안내 전단지.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353384%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=304050&bbsNo=183&nttNo=353384'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353369&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303978&bbsNo=183&nttNo=353369', '2025년 제14차 건축위원회 명단 （공개）.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353369%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303978&bbsNo=183&nttNo=353369'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303979&bbsNo=183&nttNo=353369', '2025년 제14차 건축위원회 심의안건（공개）.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353369%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303979&bbsNo=183&nttNo=353369'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353362&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303968&bbsNo=183&nttNo=353362', '붙임1. 2026년_상반기_성동문화재단_전시실_대관_공고.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353362%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303968&bbsNo=183&nttNo=353362'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303969&bbsNo=183&nttNo=353362', '붙임2. 성동문화재단（전시실_현황-도면_포함）.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353362%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303969&bbsNo=183&nttNo=353362'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303970&bbsNo=183&nttNo=353362', '붙임3. 2026_상반기_정기대관（포스터）.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353362%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303970&bbsNo=183&nttNo=353362'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353348&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303897&bbsNo=183&nttNo=353348', '서울런 포스터.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353348%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303897&bbsNo=183&nttNo=353348'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303898&bbsNo=183&nttNo=353348', '2025년 서울런 리플릿 앞면.png', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353348%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303898&bbsNo=183&nttNo=353348'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303899&bbsNo=183&nttNo=353348', '2025년 서울런 리플릿 뒷면.png', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353348%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303899&bbsNo=183&nttNo=353348'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353325&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303852&bbsNo=183&nttNo=353325', '2025년 제24차 전문위원회（굴토，해체） 심의안건.hwpx', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353325%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303852&bbsNo=183&nttNo=353325'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303853&bbsNo=183&nttNo=353325', '2025년 제24차 전문위원회（굴토，해체） 심의위원 명단（공개용）.hwpx', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353325%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303853&bbsNo=183&nttNo=353325'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353310&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303822&bbsNo=183&nttNo=353310', '2.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353310%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303822&bbsNo=183&nttNo=353310'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303864&bbsNo=183&nttNo=353310', '1080x1920, 성동이.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353310%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303864&bbsNo=183&nttNo=353310'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353308&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303813&bbsNo=183&nttNo=353308', '세계 영화 상영회 9회차.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353308%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303813&bbsNo=183&nttNo=353308'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353299&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303782&bbsNo=183&nttNo=353299', '2025 제3차 서울시 안심경광등 포스터 A4.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353299%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303782&bbsNo=183&nttNo=353299'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353278&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303704&bbsNo=183&nttNo=353278', '행사 포스터（행당시장 추수감사 사은대잔치）.JPG', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353278%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303704&bbsNo=183&nttNo=353278'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353259&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=2
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303665&bbsNo=183&nttNo=353259', '서울시 공동주택 품질점검단 품질점검 결과표.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353259%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303665&bbsNo=183&nttNo=353259'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353256&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=2
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303650&bbsNo=183&nttNo=353256', '25-0813 （최종）[인총] 조사 홍보 포스터（A4）.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353256%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303650&bbsNo=183&nttNo=353256'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353246&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=2
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303637&bbsNo=183&nttNo=353246', '2025 꿈의 오케스트라 정기연주회_포스터.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353246%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303637&bbsNo=183&nttNo=353246'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303638&bbsNo=183&nttNo=353246', '상세페이지.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353246%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303638&bbsNo=183&nttNo=353246'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353242&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=2
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303628&bbsNo=183&nttNo=353242', '2025년 제13차 건축위원회 심의（자문）의결서（공개）.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353242%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303628&bbsNo=183&nttNo=353242'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303629&bbsNo=183&nttNo=353242', '회의록（제13차）.hwpx', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353242%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303629&bbsNo=183&nttNo=353242'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353239&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=2
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303601&bbsNo=183&nttNo=353239', '바자회 안내문.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353239%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303601&bbsNo=183&nttNo=353239'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353235&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=2
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303599&bbsNo=183&nttNo=353235', '소화기 시장의 유통질서 확립을 위한 안내문.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353235%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303599&bbsNo=183&nttNo=353235'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353233&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=2
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303891&bbsNo=183&nttNo=353233', '2025년 제23차 성동구 건축 전문위원회（구조，굴토，해체） 심의의결 총괄표 및 의결서 （정정）.hwpx', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353233%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303891&bbsNo=183&nttNo=353233'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353232&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=2
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303593&bbsNo=183&nttNo=353232', '소방청 보도자료（리튬이온 배터리의 올바른 사용법 등）.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353232%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303593&bbsNo=183&nttNo=353232'
  )
LIMIT 1;

-- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353222&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=2
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303578&bbsNo=183&nttNo=353222', '추수감사절 포스터（세로형）.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353222%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303578&bbsNo=183&nttNo=353222'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303579&bbsNo=183&nttNo=353222', '아트클래스 포스터（세로형）.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%nttno=353222%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303579&bbsNo=183&nttNo=353222'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076130/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/0c47c4e8-3a10-4792-aaad-c447ecaa2cb8/download.do', '코로나19 예방접종 피해보상 안내[특별법].pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076130/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/1/get/0c47c4e8-3a10-4792-aaad-c447ecaa2cb8/download.do'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/2/get/0c47c4e8-3a10-4792-aaad-c447ecaa2cb8/download.do', '코로나19 예방접종 피해보상 신청 관련 서식(보상신청자용).pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076130/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/2/get/0c47c4e8-3a10-4792-aaad-c447ecaa2cb8/download.do'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076129/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/83720009-f698-4dd0-9098-0c564aa1b97e/download.do', '2026년 강남구 생활임금 고시문.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076129/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/1/get/83720009-f698-4dd0-9098-0c564aa1b97e/download.do'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076128/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/11/05/1ae21b23-ee93-4163-bf79-55dfbfbeefea.jpg', '1ae21b23-ee93-4163-bf79-55dfbfbeefea.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076128/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/11/05/1ae21b23-ee93-4163-bf79-55dfbfbeefea.jpg'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076127/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do', '2. 정기4차 수거등의 명령 공표문 (63개 업체)_수정.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076127/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/1/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/2/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do', '3. 1030(31조간)제품시장관리과， 아동용 섬유제품， 눈 마사지기 등 63개 제품 리콜명령_수정.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076127/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/2/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076123/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/11/03/9e290149-c3c6-4358-8db0-94a41a44911c.png', '9e290149-c3c6-4358-8db0-94a41a44911c.png', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076123/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/11/03/9e290149-c3c6-4358-8db0-94a41a44911c.png'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076122/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 01.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/1/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/2/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 02.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/2/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/3/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 03.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/3/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/4/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 04.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/4/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076130/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/0c47c4e8-3a10-4792-aaad-c447ecaa2cb8/download.do', '코로나19 예방접종 피해보상 안내[특별법].pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076130/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/1/get/0c47c4e8-3a10-4792-aaad-c447ecaa2cb8/download.do'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/2/get/0c47c4e8-3a10-4792-aaad-c447ecaa2cb8/download.do', '코로나19 예방접종 피해보상 신청 관련 서식(보상신청자용).pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076130/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/2/get/0c47c4e8-3a10-4792-aaad-c447ecaa2cb8/download.do'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076129/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/83720009-f698-4dd0-9098-0c564aa1b97e/download.do', '2026년 강남구 생활임금 고시문.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076129/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/1/get/83720009-f698-4dd0-9098-0c564aa1b97e/download.do'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076128/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/11/05/1ae21b23-ee93-4163-bf79-55dfbfbeefea.jpg', '1ae21b23-ee93-4163-bf79-55dfbfbeefea.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076128/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/11/05/1ae21b23-ee93-4163-bf79-55dfbfbeefea.jpg'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076127/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do', '2. 정기4차 수거등의 명령 공표문 (63개 업체)_수정.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076127/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/1/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/2/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do', '3. 1030(31조간)제품시장관리과， 아동용 섬유제품， 눈 마사지기 등 63개 제품 리콜명령_수정.pdf', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076127/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/2/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076123/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://www.gangnam.go.kr/upload/editor/2025/11/03/9e290149-c3c6-4358-8db0-94a41a44911c.png', '9e290149-c3c6-4358-8db0-94a41a44911c.png', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076123/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://www.gangnam.go.kr/upload/editor/2025/11/03/9e290149-c3c6-4358-8db0-94a41a44911c.png'
  )
LIMIT 1;

-- origin_url: http://www.gangnam.go.kr/board/B_000001/1076122/view.do?mid=ID05_040101
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/1/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 01.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/1/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/2/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 02.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/2/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/3/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 03.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/3/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'http://www.gangnam.go.kr/file/4/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 04.jpg', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/1076122/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'http://www.gangnam.go.kr/file/4/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do'
  )
LIMIT 1;

-- origin_url: https://news.seoul.go.kr/gov/archives/573034
INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://news.seoul.go.kr/gov/files/2025/11/690c6a31908c70.49069557.hwpx', '690c6a31908c70.49069557.hwpx', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/gov/archives/573034%' AND LOWER(origin_url) LIKE '%seoul.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://news.seoul.go.kr/gov/files/2025/11/690c6a31908c70.49069557.hwpx'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://news.seoul.go.kr/gov/files/2022/12/64818a5d56f8a3.26074412.hwp', '64818a5d56f8a3.26074412.hwp', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/gov/archives/573034%' AND LOWER(origin_url) LIKE '%seoul.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://news.seoul.go.kr/gov/files/2022/12/64818a5d56f8a3.26074412.hwp'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://news.seoul.go.kr/gov/files/2025/11/690c6a31908c70.49069557.hwpx', '690c6a31908c70.49069557.hwpx', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/gov/archives/573034%' AND LOWER(origin_url) LIKE '%seoul.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://news.seoul.go.kr/gov/files/2025/11/690c6a31908c70.49069557.hwpx'
  )
LIMIT 1;

INSERT INTO attachments (announcement_id, file_url, file_name, created_at)
SELECT id, 'https://news.seoul.go.kr/gov/files/2022/12/64818a5d56f8a3.26074412.hwp', '64818a5d56f8a3.26074412.hwp', CURRENT_TIMESTAMP
FROM announcements
WHERE LOWER(origin_url) LIKE '%/gov/archives/573034%' AND LOWER(origin_url) LIKE '%seoul.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'https://news.seoul.go.kr/gov/files/2022/12/64818a5d56f8a3.26074412.hwp'
  )
LIMIT 1;


-- ============================================
-- 참고:
-- 1. 총 55개의 attachments 데이터를 생성했습니다.
-- 2. announcement_id는 서브쿼리로 동적으로 매칭됩니다.
-- 3. 매칭 실패 시 NULL이 반환될 수 있습니다 (정상 동작).
-- 4. file_type과 local_path는 제외되었습니다.
-- ============================================