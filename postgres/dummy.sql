-- =============================================================================
-- PostgreSQL 더미 데이터 (Dummy Data for Testing and Development)
-- =============================================================================
-- 이 파일은 init.sql 이후에 실행되어야 합니다.
--
-- 📋 포함된 데이터:
--   - 사용자 2명 (일반 사용자 1명, 관리자 1명)
--   - 게시물 2개
--   - 소스 사이트 3개 (서울시청, 강남구청, 성동구청)
--   - 공지사항 10개 (FESTIVAL 5개, NOTICE 5개)
--
-- 🔐 테스트 계정:
--   - 김민수 / 1234 (일반 사용자)
--   - 관리자자 / 1234 (관리자)
--
-- 📝 적용 방법:
--
--   방법 1) PowerShell에서 수동 실행:
--     Get-Content postgres/dummy.sql | docker exec -i s13p31s301-postgres-1 psql -U karrot -d karrot_app
--
--   방법 2) Git Bash에서 수동 실행:
--     docker exec -i s13p31s301-postgres-1 psql -U karrot -d karrot_app < postgres/dummy.sql
--
--   방법 3) compose.yml 수정하여 자동 실행 (권장):
--     postgres 서비스의 volumes에 다음 줄 추가:
--       - ./postgres/dummy.sql:/docker-entrypoint-initdb.d/02-dummy.sql
--     
--     그 후 데이터베이스 초기화:
--       docker-compose down -v
--       Remove-Item -Recurse -Force .\postgres\data (PowerShell)
--       docker-compose up --build -d
--
-- 💡 사용법:
--   1. 위의 방법 중 하나로 더미 데이터를 적용합니다.
--   2. API 또는 애플리케이션에서 테스트 계정으로 로그인합니다.
--   3. 축제 목록 조회, 공지사항 필터링 등의 기능을 테스트합니다.
--
-- ⚠️  주의사항:
--   - 이 데이터는 개발/테스트 환경에서만 사용하세요.
--   - 프로덕션 환경에서는 절대 사용하지 마세요.
--   - 비밀번호는 모두 '1234'로 설정되어 있습니다.
-- =============================================================================

\c karrot_app;

-- Insert users with Korean names
-- All users have password: 1234
INSERT INTO users (username, email, password_hash, role, email_opt_in, bio, location) VALUES
    ('김민수', 'user@example.com', '$argon2id$v=19$m=65536,t=3,p=4$A1tKo6551XusxtADdEQQuQ$Tm/BYi3KtcHkZh78ZI9CiUErEvvL9h4ElPmoTyO+7Is', 'user', true, '서울의 축제를 사랑하는 시민입니다', '서울특별시 강남구'),
    ('관리자', 'admin@example.com', '$argon2id$v=19$m=65536,t=3,p=4$A1tKo6551XusxtADdEQQuQ$Tm/BYi3KtcHkZh78ZI9CiUErEvvL9h4ElPmoTyO+7Is', 'admin', true, '시스템 관리자', '서울특별시');

-- Insert posts
INSERT INTO posts (user_id, title, content) VALUES
    (1, '한강 불꽃축제 후기', '정말 멋진 불꽃놀이였어요! 내년에도 꼭 가고 싶습니다.'),
    (1, '강남 페스티벌 추천해요', '강남에서 열린 페스티벌 정말 재미있었습니다. 가족과 함께 가기 좋아요!');

-- Insert source sites (Seoul area)
INSERT INTO source_sites (name, base_url, region_code, is_active) VALUES
    ('서울시청', 'https://www.seoul.go.kr/main/index.jsp', 'seoul', true),
    ('강남구청', 'https://www.gangnam.go.kr/office/index.do', 'seoul-gangnam', true),
    ('성동구청', 'https://www.sd.go.kr/sd/index.do', 'seoul-seongdong', true);

-- Insert announcements (Seoul festivals and events)
-- FESTIVAL: 5개, NOTICE: 5개
INSERT INTO announcements (site_id, origin_url, title, content_text, summary, location, posted_at, start_at, end_at, announcement_type, status, view_count) VALUES
    (1, 'https://example.com/festival/1', '2024 서울 한강 불꽃축제', 
     '서울의 대표 축제인 한강 불꽃축제가 여의도에서 개최됩니다. 화려한 불꽃과 함께 다양한 공연이 펼쳐집니다.', 
     '서울의 가을 밤하늘을 수놓는 화려한 불꽃쇼', '서울특별시 영등포구 여의도', 
     NOW() - INTERVAL '10 days', NOW() + INTERVAL '5 days', NOW() + INTERVAL '5 days', 
     'FESTIVAL', 'ONGOING', 15200),
    
    (2, 'https://example.com/festival/2', '강남 페스티벌', 
     '강남구에서 주최하는 대규모 문화 페스티벌입니다. K-POP 공연, 거리 공연, 푸드트럭 등 다양한 프로그램이 준비되어 있습니다.', 
     '강남의 열정과 문화가 만나는 페스티벌', '서울특별시 강남구 코엑스', 
     NOW() - INTERVAL '20 days', NOW() + INTERVAL '10 days', NOW() + INTERVAL '15 days', 
     'FESTIVAL', 'ONGOING', 23400),
    
    (3, 'https://example.com/festival/3', '성수동 수제맥주 페스티벌', 
     '성동구 성수동에서 열리는 수제맥주 축제입니다. 전국 각지의 크래프트 맥주를 맛볼 수 있습니다.', 
     '핫플레이스 성수동에서 즐기는 맥주 축제', '서울특별시 성동구 성수동', 
     NOW() - INTERVAL '5 days', NOW() + INTERVAL '15 days', NOW() + INTERVAL '17 days', 
     'FESTIVAL', 'UPCOMING', 8900),
    
    (1, 'https://example.com/festival/4', '서울 빛초롱 축제', 
     '청계천에서 펼쳐지는 빛의 향연입니다. 아름다운 등불과 조명이 청계천을 밝힙니다.', 
     '청계천을 수놓는 아름다운 빛의 축제', '서울특별시 종로구 청계천', 
     NOW() - INTERVAL '15 days', NOW() + INTERVAL '20 days', NOW() + INTERVAL '30 days', 
     'FESTIVAL', 'UPCOMING', 12300),
    
    (2, 'https://example.com/festival/5', '광화문 국제 음식 축제', 
     '세계 각국의 음식을 맛볼 수 있는 음식 축제입니다. 50개국 이상의 음식 부스가 운영됩니다.', 
     '광화문 광장에서 만나는 세계의 맛', '서울특별시 종로구 광화문', 
     NOW() - INTERVAL '12 days', NOW() + INTERVAL '8 days', NOW() + INTERVAL '11 days', 
     'FESTIVAL', 'ONGOING', 18900),
    
    (3, 'https://example.com/notice/1', '코엑스 K-POP 콘서트 개최 안내', 
     '세계적인 K-POP 아티스트들의 콘서트가 코엑스에서 개최됩니다. 티켓 예매 및 입장 안내를 확인하세요.', 
     '강남에서 만나는 K-POP 스타들', '서울특별시 강남구 삼성동', 
     NOW() - INTERVAL '3 days', NOW() + INTERVAL '25 days', NOW() + INTERVAL '25 days', 
     'NOTICE', 'UPCOMING', 34500),
    
    (1, 'https://example.com/notice/2', '서울숲 문화공연 일정 안내', 
     '서울숲에서 매주 주말 다양한 공연이 진행됩니다. 재즈, 클래식, 인디 밴드 등 장르별 공연 일정을 확인하세요.', 
     '성동구 서울숲 문화공연 일정', '서울특별시 성동구 서울숲', 
     NOW() - INTERVAL '8 days', NOW() + INTERVAL '30 days', NOW() + INTERVAL '32 days', 
     'NOTICE', 'UPCOMING', 6780),
    
    (2, 'https://example.com/notice/3', '강남구 K-뷰티 체험관 운영 안내', 
     '한국 화장품과 뷰티 브랜드를 체험할 수 있는 상설 체험관이 운영됩니다. 메이크업 클래스 및 제품 시연회가 진행됩니다.', 
     'K-뷰티의 모든 것을 경험할 수 있는 체험관', '서울특별시 강남구 압구정동', 
     NOW() - INTERVAL '7 days', NOW() + INTERVAL '18 days', NOW() + INTERVAL '21 days', 
     'NOTICE', 'UPCOMING', 9450),
    
    (3, 'https://example.com/notice/4', '성수동 청년몰 팝업스토어 입점 안내', 
     '신진 디자이너와 청년 창업가들의 팝업스토어가 성수동에 오픈합니다. 패션, 액세서리, 리빙 제품 등을 만나보세요.', 
     '성수동 힙한 감성의 청년몰', '서울특별시 성동구 성수동', 
     NOW() - INTERVAL '18 days', NOW() + INTERVAL '12 days', NOW() + INTERVAL '14 days', 
     'NOTICE', 'UPCOMING', 7200),
    
    (1, 'https://example.com/notice/5', '서울광장 겨울시즌 프로그램 안내', 
     '서울광장에서 겨울 시즌 다양한 프로그램이 운영됩니다. 스케이트장, 크리스마스 마켓, 포토존 등을 즐기세요.', 
     '서울 광장의 겨울 프로그램 종합 안내', '서울특별시 중구 서울광장', 
     NOW() - INTERVAL '2 days', NOW() + INTERVAL '40 days', NOW() + INTERVAL '55 days', 
     'NOTICE', 'UPCOMING', 21500);

-- =============================================================================
-- 데이터 적용 완료!
-- =============================================================================
-- ✅ 더미 데이터가 성공적으로 추가되었습니다.
--
-- 📊 데이터 확인 쿼리:
--   SELECT COUNT(*) FROM users;          -- 사용자 수 확인 (4명 예상)
--   SELECT COUNT(*) FROM announcements;  -- 공지사항 수 확인 (10개 예상)
--   SELECT * FROM users WHERE role = 'admin';  -- 관리자 확인
--
-- 🔐 로그인 테스트:
--   - 일반 사용자: user@example.com / 1234
--   - 관리자: admin@example.com / 1234
--
-- ⚠️  보안 경고:
--   비밀번호 해시는 '1234'로 생성되었습니다.
--   프로덕션 환경에서는 절대 사용하지 마세요!
-- =============================================================================
