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
-- 주의: announcement_id는 insert_announcements.sql의 순서를 기준으로 추정되었습니다.
-- 실제 DB의 ID와 다를 수 있으므로 위 조회 결과를 확인하여 수정하세요.
INSERT INTO attachments (
    announcement_id,
    file_url,
    file_name,
    created_at
) VALUES

    -- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353348&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
    -- 매칭된 announcement_id: 2 (확인 필요)
    (2, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303897&bbsNo=183&nttNo=353348', '서울런 포스터.jpg', CURRENT_TIMESTAMP),  -- 서울런 포스터.jpg
    (2, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303898&bbsNo=183&nttNo=353348', '2025년 서울런 리플릿 앞면.png', CURRENT_TIMESTAMP),  -- 2025년 서울런 리플릿 앞면.png
    (2, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303899&bbsNo=183&nttNo=353348', '2025년 서울런 리플릿 뒷면.png', CURRENT_TIMESTAMP),  -- 2025년 서울런 리플릿 뒷면.png
    -- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353325&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
    -- 매칭된 announcement_id: 3 (확인 필요)
    (3, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303852&bbsNo=183&nttNo=353325', '2025년 제24차 전문위원회（굴토，해체） 심의안건.hwpx', CURRENT_TIMESTAMP),  -- 2025년 제24차 전문위원회（굴토，해체） 심의안건.hwpx
    (3, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303853&bbsNo=183&nttNo=353325', '2025년 제24차 전문위원회（굴토，해체） 심의위원 명단（공개용）.hwpx', CURRENT_TIMESTAMP),  -- 2025년 제24차 전문위원회（굴토，해체） 심의위원 명단（공개용）.hwpx
    -- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353310&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
    -- 매칭된 announcement_id: 4 (확인 필요)
    (4, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303822&bbsNo=183&nttNo=353310', '2.jpg', CURRENT_TIMESTAMP),  -- 2.jpg
    (4, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303864&bbsNo=183&nttNo=353310', '1080x1920, 성동이.jpg', CURRENT_TIMESTAMP),  -- 1080x1920, 성동이.jpg
    -- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353308&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
    -- 매칭된 announcement_id: 5 (확인 필요)
    (5, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303813&bbsNo=183&nttNo=353308', '세계 영화 상영회 9회차.jpg', CURRENT_TIMESTAMP),  -- 세계 영화 상영회 9회차.jpg
    -- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353299&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
    -- 매칭된 announcement_id: 6 (확인 필요)
    (6, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303782&bbsNo=183&nttNo=353299', '2025 제3차 서울시 안심경광등 포스터 A4.jpg', CURRENT_TIMESTAMP),  -- 2025 제3차 서울시 안심경광등 포스터 A4.jpg
    -- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353278&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
    -- 매칭된 announcement_id: 7 (확인 필요)
    (7, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303704&bbsNo=183&nttNo=353278', '행사 포스터（행당시장 추수감사 사은대잔치）.JPG', CURRENT_TIMESTAMP),  -- 행사 포스터（행당시장 추수감사 사은대잔치）.JPG
    -- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353259&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
    -- 매칭된 announcement_id: 8 (확인 필요)
    (8, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303665&bbsNo=183&nttNo=353259', '서울시 공동주택 품질점검단 품질점검 결과표.pdf', CURRENT_TIMESTAMP),  -- 서울시 공동주택 품질점검단 품질점검 결과표.pdf
    -- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353256&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
    -- 매칭된 announcement_id: 9 (확인 필요)
    (9, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303650&bbsNo=183&nttNo=353256', '25-0813 （최종）[인총] 조사 홍보 포스터（A4）.jpg', CURRENT_TIMESTAMP),  -- 25-0813 （최종）[인총] 조사 홍보 포스터（A4）.jpg
    -- origin_url: https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353246&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1
    -- ⚠️ announcement_id를 찾을 수 없습니다. 수동으로 매칭하세요.
    (NULL, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303637&bbsNo=183&nttNo=353246', '2025 꿈의 오케스트라 정기연주회_포스터.jpg', CURRENT_TIMESTAMP),  -- 2025 꿈의 오케스트라 정기연주회_포스터.jpg
    (NULL, 'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303638&bbsNo=183&nttNo=353246', '상세페이지.jpg', CURRENT_TIMESTAMP),  -- 상세페이지.jpg
    -- origin_url: http://www.gangnam.go.kr/board/B_000001/1076129/view.do?mid=ID05_040101
    -- 매칭된 announcement_id: 11 (확인 필요)
    (11, 'http://www.gangnam.go.kr/file/1/get/83720009-f698-4dd0-9098-0c564aa1b97e/download.do', '2026년 강남구 생활임금 고시문.pdf', CURRENT_TIMESTAMP),  -- 2026년 강남구 생활임금 고시문.pdf
    -- origin_url: http://www.gangnam.go.kr/board/B_000001/1076127/view.do?mid=ID05_040101
    -- 매칭된 announcement_id: 12 (확인 필요)
    (12, 'http://www.gangnam.go.kr/file/1/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do', '2. 정기4차 수거등의 명령 공표문 (63개 업체)_수정.pdf', CURRENT_TIMESTAMP),  -- 2. 정기4차 수거등의 명령 공표문 (63개 업체)_수정.pdf
    (12, 'http://www.gangnam.go.kr/file/2/get/c0b7bfca-ed63-413c-885e-8cca5d49a87e/download.do', '3. 1030(31조간)제품시장관리과， 아동용 섬유제품， 눈 마사지기 등 63개 제품 리콜명령_수정.pdf', CURRENT_TIMESTAMP),  -- 3. 1030(31조간)제품시장관리과， 아동용 섬유제품， 눈 마사지기 등 63개 제품 리콜명령_수정.pdf
    -- origin_url: http://www.gangnam.go.kr/board/B_000001/1076123/view.do?mid=ID05_040101
    -- ⚠️ announcement_id를 찾을 수 없습니다. 수동으로 매칭하세요.
    (NULL, 'https://www.gangnam.go.kr/upload/editor/2025/11/03/9e290149-c3c6-4358-8db0-94a41a44911c.png', '9e290149-c3c6-4358-8db0-94a41a44911c.png', CURRENT_TIMESTAMP),  -- 9e290149-c3c6-4358-8db0-94a41a44911c.png
    -- origin_url: http://www.gangnam.go.kr/board/B_000001/1076122/view.do?mid=ID05_040101
    -- 매칭된 announcement_id: 16 (확인 필요)
    (16, 'http://www.gangnam.go.kr/file/1/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 01.jpg', CURRENT_TIMESTAMP),  -- 03_강남구 01.jpg
    (16, 'http://www.gangnam.go.kr/file/2/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 02.jpg', CURRENT_TIMESTAMP),  -- 03_강남구 02.jpg
    (16, 'http://www.gangnam.go.kr/file/3/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 03.jpg', CURRENT_TIMESTAMP),  -- 03_강남구 03.jpg
    (16, 'http://www.gangnam.go.kr/file/4/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do', '03_강남구 04.jpg', CURRENT_TIMESTAMP),  -- 03_강남구 04.jpg
    -- origin_url: http://www.gangnam.go.kr/board/B_000001/1076117/view.do?mid=ID05_040101
    -- 매칭된 announcement_id: 19 (확인 필요)
    (19, 'http://www.gangnam.go.kr/file/1/get/3116e1b5-345c-43d4-8b65-17535a9e3d87/download.do', '[붙임] (제2025-733호) 일차의료 방문진료 수가 시범사업(의과， 한의) 참여기관 공모(안).hwpx', CURRENT_TIMESTAMP),  -- [붙임] (제2025-733호) 일차의료 방문진료 수가 시범사업(의과， 한의) 참여기관 공모(안).hwpx
    (19, 'http://www.gangnam.go.kr/file/2/get/3116e1b5-345c-43d4-8b65-17535a9e3d87/download.do', '[붙임] 일차의료 방문진료 수가 시범사업 지침(2024.11.)_241111.pdf', CURRENT_TIMESTAMP),  -- [붙임] 일차의료 방문진료 수가 시범사업 지침(2024.11.)_241111.pdf
    (19, 'http://www.gangnam.go.kr/file/3/get/3116e1b5-345c-43d4-8b65-17535a9e3d87/download.do', '[붙임] 일차의료 한의 방문진료 수가 시범사업 지침 개정(안)_241231.pdf', CURRENT_TIMESTAMP),  -- [붙임] 일차의료 한의 방문진료 수가 시범사업 지침 개정(안)_241231.pdf
    -- origin_url: https://news.seoul.go.kr/gov/archives/572956
    -- ⚠️ announcement_id를 찾을 수 없습니다. 수동으로 매칭하세요.
    (NULL, 'https://news.seoul.go.kr/gov/files/2025/11/690be8494076c4.83360487.jpg', '690be8494076c4.83360487.jpg', CURRENT_TIMESTAMP),  -- 690be8494076c4.83360487.jpg
    -- origin_url: https://news.seoul.go.kr/culture/archives/530845
    -- 매칭된 announcement_id: 23 (확인 필요)
    (23, 'https://news.seoul.go.kr/culture/files/2025/02/67a95cfc6e7776.71555593.pdf', '67a95cfc6e7776.71555593.pdf', CURRENT_TIMESTAMP),  -- 67a95cfc6e7776.71555593.pdf
    (23, 'https://news.seoul.go.kr/culture/files/2025/02/67a95cfb850470.63654901.pdf', '67a95cfb850470.63654901.pdf', CURRENT_TIMESTAMP),  -- 67a95cfb850470.63654901.pdf
    -- origin_url: https://news.seoul.go.kr/economy/archives/569584
    -- 매칭된 announcement_id: 24 (확인 필요)
    (24, 'https://news.seoul.go.kr/economy/files/2025/11/690bdeac255b12.31812888.hwp', '690bdeac255b12.31812888.hwp', CURRENT_TIMESTAMP),  -- 690bdeac255b12.31812888.hwp
    (24, 'https://news.seoul.go.kr/economy/files/2025/11/690bdeb35b8651.55283848.hwp', '690bdeb35b8651.55283848.hwp', CURRENT_TIMESTAMP),  -- 690bdeb35b8651.55283848.hwp
    -- origin_url: https://news.seoul.go.kr/welfare/archives/574738
    -- 매칭된 announcement_id: 25 (확인 필요)
    (25, 'https://news.seoul.go.kr/welfare/files/2025/11/690afbe316da96.16409175.zip', '690afbe316da96.16409175.zip', CURRENT_TIMESTAMP),  -- 690afbe316da96.16409175.zip

-- ============================================
-- 참고:
-- 1. 매칭 성공: 27개, 매칭 실패: 4개
-- 2. announcement_id가 NULL인 경우, 위 조회 결과를 참고하여 수동으로 매칭하세요.
-- 3. file_type과 local_path는 제외되었습니다.
-- ============================================