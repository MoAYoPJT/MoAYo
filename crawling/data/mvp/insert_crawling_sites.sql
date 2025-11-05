BEGIN;
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT id FROM source_sites WHERE name = '성동구청'), 'https://www.sd.go.kr/main/selectBbsNttList.do?bbsNo=183&key=1472&', '성동구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT id FROM source_sites WHERE name = '강남구청'), 'http://www.gangnam.go.kr/board/B_000001/list.do?mid=FM040101', '강남구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT id FROM source_sites WHERE name = '대전광역시청'), 'http://www.daejeon.go.kr/drh/MediaList.do?menuSeq=2558', '대전광역시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT id FROM source_sites WHERE name = '유성구청'), 'https://www.yuseong.go.kr/bbs/BBSMSTR_000000000099/list.do', '유성구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT id FROM source_sites WHERE name = '대덕구청'), 'http://www.daedeok.go.kr/dpt/dpt04/DPT040101_cmmBoardList.do', '대덕구청 공지사항', true);

COMMIT;