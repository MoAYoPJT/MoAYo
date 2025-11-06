BEGIN;

INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서울특별시청'), 'http://www.seoul.go.kr/v2012/news/list.html?tr_code=gnb_news', '서울특별시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '종로구청'), 'http://www.jongno.go.kr/portal/bbs/selectBoardList.do?bbsId=BBSMSTR_000000000201&menuId=1752&menuNo=1752', '종로구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '중구청'), 'http://www.junggu.seoul.kr/content.do?cmsid=14231', '중구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '용산구청'), 'https://www.yongsan.go.kr/portal/bbs/B0000041/list.do?menuNo=200228', '용산구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '성동구청'), 'https://www.sd.go.kr/main/selectBbsNttList.do?bbsNo=183&key=1472&', '성동구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '광진구청'), 'http://www.gwangjin.go.kr/portal/bbs/B0000001/list.do?menuNo=200190', '광진구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동대문구청'), 'https://www.ddm.go.kr/www/selectBbsNttList.do?bbsNo=38&key=198', '동대문구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '중랑구청'), 'http://www.jungnang.go.kr/portal/bbs/list/B0000002.do?menuNo=200473', '중랑구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '성북구청'), 'https://www.sb.go.kr/www/selectBbsNttList.do?bbsNo=41&key=6350', '성북구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '강북구청'), 'https://staff.gangbuk.go.kr/portal/bbs/B0000145/list.do?menuNo=200081', '강북구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '도봉구청'), 'https://www.dobong.go.kr/bbs.asp?code=10008769', '도봉구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '노원구청'), 'https://www.nowon.kr/www/user/bbs/BD_selectBbsList.do?q_bbsCode=1001&q_estnColumn1=11', '노원구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '은평구청'), 'https://www.ep.go.kr/www/selectBbsNttList.do?bbsNo=42&key=744', '은평구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서대문구청'), 'http://www.sdm.go.kr/news/news/notice.do', '서대문구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '마포구청'), 'http://www.mapo.go.kr/site/main/board/notice/list', '마포구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '양천구청'), 'http://www.yangcheon.go.kr/site/yangcheon/ex/bbs/List.do?cbIdx=254', '양천구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '강서구청'), 'https://www.gangseo.seoul.kr/gs040101', '강서구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '구로구청'), 'https://www.guro.go.kr/www/selectBbsNttList.do?bbsNo=662&key=1790&', '구로구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '금천구청'), 'https://www.geumcheon.go.kr/portal/selectBbsNttList.do?bbsNo=4&key=293', '금천구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '영등포구청'), 'https://www.ydp.go.kr/www/selectBbsNttList.do?bbsNo=40&key=2848&', '영등포구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동작구청'), 'http://www.dongjak.go.kr/portal/bbs/B0000022/list.do?menuNo=200641', '동작구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '관악구청'), 'http://www.gwanak.go.kr/site/gwanak/ex/bbs/List.do?cbIdx=239', '관악구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서초구청'), 'http://www.seocho.go.kr/site/seocho/ex/bbs/List.do?cbIdx=57', '서초구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '강남구청'), 'http://www.gangnam.go.kr/board/B_000001/list.do?mid=FM040101', '강남구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '송파구청'), 'https://www.songpa.go.kr/www/selectBbsNttList.do?bbsNo=92&key=2775&', '송파구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '강동구청'), 'https://www.gangdong.go.kr/web/newportal/bbs/b_068/list?baCategory1=U0072', '강동구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '부산광역시청'), 'http://www.busan.go.kr/nbnews', '부산광역시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '중구청'), 'http://www.bsjunggu.go.kr/board/list.junggu?boardId=BBS_0000001&menuCd=DOM_000000103001001000&contentsSid=101', '중구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서구청'), 'http://www.bsseogu.go.kr/board/list.bsseogu?boardId=BBS_0000039&menuCd=DOM_000000103001012000&contentsSid=877&cpath=', '서구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동구청'), 'http://www.bsdonggu.go.kr/board/list.donggu?boardId=BBS_0000023&menuCd=DOM_000000103001001000&contentsSid=276', '동구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '영도구청'), 'http://www.yeongdo.go.kr/00000/00007/00008.web', '영도구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '부산진구청'), 'https://www.busanjin.go.kr/board/list.busanjin?boardId=BBS_0000009&menuCd=DOM_000000110001001000&contentsSid=316&cpath=', '부산진구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동래구청'), 'http://www.dongnae.go.kr/board/list.dongnae?boardId=BBS_0000012&menuCd=DOM_000000103001001000&contentsSid=41&cpath=', '동래구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '남구청'), 'http://www.bsnamgu.go.kr/board/list.namgu?boardId=BBS_0000001&menuCd=DOM_000000105001001000&contentsSid=136&cpath=', '남구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '북구청'), 'https://www.bsbukgu.go.kr/board/list.bsbukgu?boardId=BBS_0000023&menuCd=DOM_000000105001001000&contentsSid=368&cpath=', '북구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '해운대구청'), 'http://www.haeundae.go.kr/board/list.do?boardId=BBS_0000038&menuCd=DOM_000000104001001000&contentsSid=100', '해운대구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '사하구청'), 'http://www.saha.go.kr/portal/bbs/list.do?ptIdx=22&mId=0301010000', '사하구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '금정구청'), 'http://www.geumjeong.go.kr/board/list.geumj?boardId=BBS_0000004&menuCd=DOM_000000124002001000&contentsSid=3855&cpath=', '금정구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '강서구청'), 'https://www.bsgangseo.go.kr/portal/board/post/list.do?bcIdx=500&mid=0501010000&token=1739334701754', '강서구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '연제구청'), 'http://www.yeonje.go.kr/inews/main.do', '연제구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '수영구청'), 'http://www.suyeong.go.kr/board/list.suyeong?boardId=BBS_0000001&menuCd=DOM_000000103001001000&contentsSid=221', '수영구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '사상구청'), 'https://www.sasang.go.kr/news/index.sasang', '사상구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '기장군청'), 'http://www.gijang.go.kr/board/list.gijang?boardId=BBS_0000002&menuCd=DOM_000000101001001000&contentsSid=12&cpath=', '기장군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '대구광역시청'), 'https://www.daegu.go.kr/index.do?menu_id=00000854', '대구광역시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '중구청'), 'http://www.jung.daegu.kr/new/pages/administration/page.html?mc=0157', '중구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동구청'), 'https://www.dong.daegu.kr/portal/board/post/list.do?bcIdx=500&mid=0201010000&token=1706162215124', '동구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서구청'), 'https://www.dgs.go.kr/portal/board/post/list.do?bcIdx=566&mid=0601010000&token=1747370338925', '서구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '남구청'), 'http://nam.daegu.kr/;jsessionid=6492B46DF868DAAF94F7361998512733.tomcat1?menu_id=00000848&menu_link=/icms/bbs/selectBoardList.do?bbsId=BBSMSTR_000000000591', '남구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '북구청'), 'http://www.buk.daegu.kr/index.do?menu_id=00000195', '북구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '수성구청'), 'https://www.suseong.kr/?menu_id=00000063', '수성구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '달서구청'), 'https://dalseo.daegu.kr/?menu_id=10000102', '달서구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '달성군청'), 'http://www.dalseong.daegu.kr/index.do?menu_id=00000193', '달성군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '군위군청'), 'https://www.gunwi.go.kr/ko/page.do?mnu_uid=101&', '군위군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '인천광역시청'), 'https://www.incheon.go.kr/IC010101', '인천광역시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '중구청'), 'https://www.icjg.go.kr/krcm01b', '중구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동구청'), 'https://www.icdonggu.go.kr/main/information/news/notice.jsp', '동구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '남구청'), 'https://www.michuhol.go.kr/main/board/list.do?board_code=board_1', '남구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '연수구청'), 'http://www.yeonsu.go.kr/main/community/notify/notice.asp', '연수구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '남동구청'), 'http://www.namdong.go.kr/main/bbs/bbsMsgList.do?bcd=notice', '남동구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '부평구청'), 'http://www.icbp.go.kr/main/participation/news/notice.jsp', '부평구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '계양구청'), 'http://www.gyeyang.go.kr/open_content/main/bbs/bbsMsgList.do?bcd=board_4', '계양구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서구청'), 'http://www.seo.incheon.kr/open_content/main/community/news/notice.jsp', '서구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '강화군청'), 'http://www.ganghwa.go.kr/open_content/main/ganghwa/news/notice.jsp', '강화군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '옹진군청'), 'http://www.ongjin.go.kr/open_content/main/community/board/notice.jsp', '옹진군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '광주광역시청'), 'https://www.gwangju.go.kr/boardList.do?boardId=BD_0000000022&pageId=www788', '광주광역시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동구청'), 'http://www.donggu.kr/board.es?mid=a10101010000&bid=0001', '동구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서구청'), 'https://www.seogu.gwangju.kr/board.es?mid=a10311010100&bid=0034&act=listC&gon=C', '서구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '남구청'), 'http://www.namgu.gwangju.kr/board.es?mid=a10604010000&bid=0001', '남구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '북구청'), 'https://bukgu.gwangju.kr/board.es?mid=a10201010000&bid=0114', '북구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '광산구청'), 'https://www.gwangsan.go.kr/boardList.do?boardId=NEWS_NEW&pageId=www3', '광산구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '대전광역시청'), 'http://www.daejeon.go.kr/drh/MediaList.do?menuSeq=2558', '대전광역시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동구청'), 'https://www.donggu.go.kr/dg/kor/article/newsNotice', '동구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '중구청'), 'https://www.djjunggu.go.kr/bbs/BBSMSTR_000000000136/list.do', '중구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서구청'), 'https://www.seogu.go.kr/bbs/BBSMSTR_000000000275/list.do', '서구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '유성구청'), 'https://www.yuseong.go.kr/bbs/BBSMSTR_000000000099/list.do', '유성구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '대덕구청'), 'http://www.daedeok.go.kr/dpt/dpt04/DPT040101_cmmBoardList.do', '대덕구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '울산광역시청'), 'https://www.ulsan.go.kr/u/rep/bbs/list.ulsan?bbsId=BBS_0000000000000003&mId=001004001001000000', '울산광역시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '중구청'), 'https://www.junggu.ulsan.kr/board/view.ulsan?boardId=BBS_0000057&contentsSid=1&paging=ok&startPage=1&dataSid=707524&menuCd=DOM_000000102003001000', '중구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '남구청'), 'http://www.ulsannamgu.go.kr/cop/bbs/selectBoardList.do?bbsId=namguNews', '남구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동구청'), 'https://www.donggu.ulsan.kr/cop/bbs/selectBoardList.do?bbsId=BBSMSTR_000000000323', '동구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '북구청'), 'http://www.bukgu.ulsan.kr/lay1/bbs/S1T62C83/A/1/list.do', '북구청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '울주군'), 'https://www.ulju.ulsan.kr/ulju/bbs/list.do?ptIdx=145&mId=0404010000', '울주군 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '경기도청'), 'https://gnews.gg.go.kr/briefing/brief_gongbo.do', '경기도청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '수원시청'), 'http://www.suwon.go.kr/web/board/BD_board.list.do?bbsCd=1042', '수원시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '용인시청'), 'http://www.yongin.go.kr/user/bbs/BD_selectBbsList.do?q_bbsCode=1001&q_clCode=1', '용인시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '고양시청'), 'https://www.goyang.go.kr/www/user/bbs/BD_selectBbsList.do?q_bbsCode=1030', '고양시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '화성시청'), 'http://www.hscity.go.kr/www/user/bbs/BD_selectBbsList.do?q_bbsCode=1019', '화성시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '성남시청'), 'http://www.seongnam.go.kr/city/1000052/30001/bbsList.do', '성남시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '부천시청'), 'https://www.bucheon.go.kr/site/program/board/basicboard/list?boardtypeid=26736&menuid=148002001001', '부천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '남양주시청'), 'https://www.nyj.go.kr/www/selectBbsNttList.do?key=2481&bbsNo=62', '남양주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '안산시청'), 'https://www.ansan.go.kr/www/common/bbs/selectPageListBbs.do?bbs_code=B0214', '안산시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '평택시청'), 'http://www.pyeongtaek.go.kr/pyeongtaek/bbs/list.do?ptIdx=41&mId=0401010000', '평택시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '안양시청'), 'http://www.anyang.go.kr/main/selectBbsNttList.do?bbsNo=62&key=259', '안양시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '시흥시청'), 'http://www.siheung.go.kr/main/bbs/list.do?ptIdx=46&mId=0401010000', '시흥시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '파주시청'), 'http://www.paju.go.kr/www/user/bbs/BD_selectBbsList.do?q_bbsCode=1018', '파주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '의정부시청'), 'http://www.ui4u.go.kr/portal/bbs/list/B0000043.do?menuNo=200840', '의정부시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '김포시청'), 'http://www.gimpo.go.kr/news/index.do', '김포시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '광명시청'), 'http://www.gm.go.kr/pt/user/bbs/list.do?bbsNo=4&page=1&mId=0301010000', '광명시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '광주시청'), 'https://www.gjcity.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '광주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '군포시청'), 'http://www.gunpo.go.kr/www/selectBbsNttList.do?bbsNo=2&key=627', '군포시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '오산시청'), 'http://www.osan.go.kr/portal/bbs/list.do?ptIdx=99&mId=0401010000', '오산시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '이천시청'), 'https://www.icheon.go.kr/portal/selectBbsNttList.do?bbsNo=8&key=561&', '이천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '안성시청'), 'http://www.anseong.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '안성시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '하남시청'), 'http://www.hanam.go.kr/www/selectBbsNttList.do?bbsNo=16&key=292', '하남시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '의왕시청'), 'https://www.uiwang.go.kr/humanframe/theme/uiwang/html/sub03/0301.asp', '의왕시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '양주시청'), 'http://www.yangju.go.kr/www/selectBbsNttList.do?bbsNo=2&key=261', '양주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '포천시청'), 'https://www.pocheon.go.kr/www/selectBbsNttList.do?key=2439&bbsNo=38&', '포천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '여주시청'), 'http://www.yeoju.go.kr/main/bbs/list.do?ptIdx=1&mId=0401010000', '여주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동두천시청'), 'http://www.ddc.go.kr/ddc/bbs/list.do?ptIdx=1&mId=0401010000', '동두천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '과천시청'), 'http://www.gccity.go.kr/portal/bbs/list.do?ptIdx=101&mId=0401010000', '과천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '양평군청'), 'https://www.yp21.go.kr/www/selectBbsNttList.do?bbsNo=4&key=335', '양평군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '연천군청'), 'https://www.yeoncheon.go.kr/www/selectBbsNttList.do?bbsNo=36&key=363&', '연천군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '가평군청'), 'https://www.gp.go.kr/portal/selectBbsNttList.do?bbsNo=5&key=465&', '가평군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '강원도청'), 'https://www.provin.gangwon.kr/gw/portal/sub05_01', '강원도청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '춘천시청'), 'http://www.city.chuncheon.go.kr/www/selectBbsNttList.do?bbsNo=12&key=210', '춘천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '원주시청'), 'http://www.wonju.go.kr/www/selectBbsNttList.do?bbsNo=38&key=227', '원주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '강릉시청'), 'http://www.gn.go.kr/www/selectBbsNttList.do?bbsNo=38&key=230', '강릉시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '동해시청'), 'http://www.dh.go.kr/www/selectBbsNttList.do?bbsNo=35&key=259', '동해시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '태백시청'), 'http://www.taebaek.go.kr/www/selectBbsNttList.do?bbsNo=42&key=273', '태백시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '속초시청'), 'http://www.sokcho.go.kr/portal/open/sokchonews/notice', '속초시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '삼척시청'), 'http://www.samcheok.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '삼척시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '홍천군청'), 'https://www.hongcheon.go.kr/portal/bbs/list.do?ptIdx=30&mId=0401010000', '홍천군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '횡성군청'), 'https://www.hsg.go.kr/www/selectBbsNttList.do?bbsNo=39&key=238', '횡성군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '영월군청'), 'http://www.yw.go.kr/www/selectBbsNttList.do?bbsNo=31&key=224', '영월군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '평창군청'), 'http://www.happy700.or.kr/www/selectBbsNttList.do?bbsNo=34&key=222', '평창군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '정선군청'), 'http://www.jeongseon.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '정선군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '철원군청'), 'http://www.cwg.go.kr/www/selectBbsNttList.do?bbsNo=31&key=221', '철원군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '화천군청'), 'http://www.ihc.go.kr/www/selectBbsNttList.do?bbsNo=29&key=219', '화천군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '양구군청'), 'http://www.yanggu.go.kr/www/selectBbsNttList.do?bbsNo=30&key=220', '양구군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '인제군청'), 'http://www.inje.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '인제군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '고성군청'), 'http://www.gwgs.go.kr/www/selectBbsNttList.do?bbsNo=37&key=229', '고성군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '양양군청'), 'https://www.yangyang.go.kr/www/selectBbsNttList.do?bbsNo=33&key=225', '양양군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '충청북도청'), 'http://www.chungbuk.go.kr/www/selectBbsNttList.do?key=413&bbsNo=36', '충청북도청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '청주시청'), 'http://www.cheongju.go.kr/www/selectBbsNttList.do?key=281&bbsNo=35', '청주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '충주시청'), 'http://www.chungju.go.kr/www/selectBbsNttList.do?key=212&bbsNo=31', '충주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '제천시청'), 'http://www.jecheon.go.kr/www/selectBbsNttList.do?key=302&bbsNo=37', '제천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '보은군청'), 'http://www.boeun.go.kr/www/selectBbsNttList.do?key=276&bbsNo=34', '보은군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '옥천군청'), 'http://www.oc.go.kr/www/selectBbsNttList.do?key=285&bbsNo=35', '옥천군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '영동군청'), 'http://www.yd21.go.kr/www/selectBbsNttList.do?key=279&bbsNo=34', '영동군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '증평군청'), 'http://www.jp.go.kr/www/selectBbsNttList.do?key=312&bbsNo=42', '증평군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '진천군청'), 'http://www.jincheon.go.kr/www/selectBbsNttList.do?key=284&bbsNo=34', '진천군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '괴산군청'), 'http://www.goesan.go.kr/www/selectBbsNttList.do?key=275&bbsNo=33', '괴산군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '음성군청'), 'http://www.eumseong.go.kr/www/selectBbsNttList.do?key=269&bbsNo=31', '음성군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '단양군청'), 'http://www.danyang.go.kr/www/selectBbsNttList.do?key=311&bbsNo=38', '단양군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '충청남도청'), 'http://www.chungnam.go.kr/cnnet/board.do?b_code=61', '충청남도청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '천안시청'), 'http://www.cheonan.go.kr/www/smart/bbs/B0000001/list.do?mId=0401010000', '천안시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '공주시청'), 'http://www.gongju.go.kr/bbs/BBSMSTR_000000000080/list.do', '공주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '보령시청'), 'http://www.brcn.go.kr/bbs/BBSMSTR_000000000080/list.do', '보령시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '아산시청'), 'http://www.asan.go.kr/main/cms/?m=0301010000', '아산시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서산시청'), 'https.www.seosan.go.kr/www/bbs/B0000001/list.do?mId=0401010000', '서산시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '논산시청'), 'http://www.nonsan.go.kr/www/bbs/B0000001/list.do?mId=0401010000', '논산시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '계룡시청'), 'http://www.gyeryong.go.kr/html/sub05/0501.html', '계룡시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '당진시청'), 'http://www.dangjin.go.kr/bbs/B0000001/list.do?mId=0401010000', '당진시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '금산군청'), 'http://www.geumsan.go.kr/www/bbs/B0000001/list.do?mId=0401010000', '금산군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '부여군청'), 'http://www.buyeo.go.kr/bbs/BBSMSTR_000000000080/list.do', '부여군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서천군청'), 'http://www.seocheon.go.kr/bbs/B0000001/list.do?mId=0401010000', '서천군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '청양군청'), 'http://www.cheongyang.go.kr/cop/bbs/BBSMSTR_000000000080/selectBoardList.do', '청양군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '홍성군청'), 'http://www.hongseong.go.kr/bbs/B0000001/list.do?mId=0401010000', '홍성군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '예산군청'), 'http://www.yesan.go.kr/cop/bbs/BBSMSTR_000000000080/selectBoardList.do', '예산군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '태안군청'), 'http://www.taean.go.kr/cop/bbs/BBSMSTR_000000000080/selectBoardList.do', '태안군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '전라북도청'), 'http://www.jeonbuk.go.kr/board/list.jeonbuk?boardId=BBS_0000018&menuCd=DOM_000000102001001000&contentsSid=19&cpath=', '전라북도청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '전주시청'), 'http://www.jeonju.go.kr/plan/list.9jp?menuCd=999000300100000000', '전주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '군산시청'), 'http://www.gunsan.go.kr/main/m_01/m_01_01', '군산시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '익산시청'), 'http://www.iksan.go.kr/board/list.iksan?boardId=BBS_0000009&menuCd=DOM_000000102001001000&contentsSid=19&cpath=', '익산시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '정읍시청'), 'http://www.jeongeup.go.kr/board/list.jeongeup?boardId=BBS_0000010&menuCd=DOM_000000102001001000&contentsSid=20&cpath=', '정읍시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '남원시청'), 'http://www.namwon.go.kr/board/list.namwon?boardId=BBS_0000010&menuCd=DOM_000000102001001000&contentsSid=20&cpath=', '남원시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '김제시청'), 'http://www.gimje.go.kr/board/list.gimje?boardId=BBS_0000010&menuCd=DOM_000000102001001000&contentsSid=19&cpath=', '김제시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '완주군청'), 'http://www.wanju.go.kr/index.wanju?menuCd=DOM_000000102001001000', '완주군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '진안군청'), 'http://www.jinan.go.kr/board/list.jinan?boardId=BBS_0000011&menuCd=DOM_000000102001001000&contentsSid=20&cpath=', '진안군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '무주군청'), 'http://www.muju.go.kr/board/list.muju?boardId=BBS_0000010&menuCd=DOM_000000102001001000&contentsSid=19&cpath=', '무주군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '장수군청'), 'http://www.jangsu.go.kr/board/list.jangsu?boardId=BBS_0000010&menuCd=DOM_000000102001001000&contentsSid=20&cpath=', '장수군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '임실군청'), 'http://www.imsil.go.kr/board/list.imsil?boardId=BBS_0000010&menuCd=DOM_000000102001001000&contentsSid=19&cpath=', '임실군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '순창군청'), 'http://www.sunchang.go.kr/board/list.sunchang?boardId=BBS_0000010&menuCd=DOM_000000102001001000&contentsSid=19&cpath=', '순창군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '고창군청'), 'http://www.gochang.go.kr/board/list.gochang?boardId=BBS_0000010&menuCd=DOM_000000102001001000&contentsSid=20&cpath=', '고창군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '부안군청'), 'http://www.buan.go.kr/board/list.buan?boardId=BBS_0000010&menuCd=DOM_000000102001001000&contentsSid=20&cpath=', '부안군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '전라남도청'), 'https://www.jeonnam.go.kr/board/List.do?boardId=NOTICE&pageId=www501', '전라남도청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '목포시청'), 'http://www.mokpo.go.kr/www/open_admin/news/notice', '목포시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '여수시청'), 'http://www.yeosu.go.kr/www/yocc/news/notice/common', '여수시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '순천시청'), 'http://www.suncheon.go.kr/news/notice/0001/', '순천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '나주시청'), 'http://www.naju.go.kr/www/government/news/notice', '나주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '광양시청'), 'http://www.gwangyang.go.kr/www/news/admin/notice', '광양시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '담양군청'), 'http://www.damyang.go.kr/index.damyang?menuCd=DOM_000000102001001000', '담양군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '곡성군청'), 'http://www.gokseong.go.kr/www/government/news/notice', '곡성군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '구례군청'), 'http://www.gurye.go.kr/www/information/news/notice', '구례군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '고흥군청'), 'http://www.goheung.go.kr/www/goverment/news/notice', '고흥군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '보성군청'), 'http://www.boseong.go.kr/www/open_admin/news/notice', '보성군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '화순군청'), 'http://www.hwasun.go.kr/www/data/news/notice', '화순군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '장흥군청'), 'http://www.jangheung.go.kr/www/data/news/notice', '장흥군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '강진군청'), 'http://www.gangjin.go.kr/www/open_admin/news/notice', '강진군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '해남군청'), 'http://www.haenam.go.kr/www/open_admin/news/notice', '해남군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '영암군청'), 'http://www.yeongam.go.kr/www/open_admin/news/notice', '영암군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '무안군청'), 'http://www.muan.go.kr/www/open_admin/news/notice', '무안군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '함평군청'), 'http://www.hampyeong.go.kr/www/open_admin/news/notice', '함평군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '영광군청'), 'http://www.yeonggwang.go.kr/www/open_admin/news/notice', '영광군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '장성군청'), 'http://www.jangseong.go.kr/www/open_admin/news/notice', '장성군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '완도군청'), 'http://www.wando.go.kr/www/open_admin/news/notice', '완도군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '진도군청'), 'http://www.jindo.go.kr/www/open_admin/news/notice', '진도군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '신안군청'), 'http://www.shinan.go.kr/www/open_admin/news/notice', '신안군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '경상북도청'), 'http://www.gb.go.kr/Main/open_contents/section/wel/page.do?mnu_uid=2066&bd_uid=95801&multi_select=Y&srch_mu_uid_son=2066&srch_mu_uid_son_sub=2068&srch_mu_uid_son_sub_sub=12143', '경상북도청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '포항시청'), 'http://www.pohang.go.kr/pohang/bbs/list.do?ptIdx=1&mId=0401010000', '포항시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '경주시청'), 'http://www.gyeongju.go.kr/open_content/ko/page.do?parm_menu_idx=1331&prgm_id=00001001&code_idx=101119&str_url=BD_list', '경주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '김천시청'), 'https_www.gc.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '김천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '안동시청'), 'https_www.andong.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '안동시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '구미시청'), 'https://www.gumi.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '구미시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '영주시청'), 'https://www.yeongju.go.kr/open_contents/main/page.do?parm_menu_idx=14&prgm_id=00000171&code_idx=101014&str_url=BD_list', '영주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '영천시청'), 'https://www.yc.go.kr/open_contents/main/page.do?parm_menu_idx=111&prgm_id=00000011&code_idx=101014&str_url=BD_list', '영천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '상주시청'), 'http://www.sangju.go.kr/board/list.do?board_id=sangju_notice&menu_id=0201010000', '상주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '문경시청'), 'http://www.gbmg.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '문경시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '경산시청'), 'https_www.gbgs.go.kr/open_contents/main/page.do?parm_menu_idx=10&prgm_id=00000030&code_idx=101014&str_url=BD_list', '경산시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '의성군청'), 'https_www.usc.go.kr/open_contents/main/page.do?parm_menu_idx=15&prgm_id=00000017&code_idx=101011&str_url=BD_list', '의성군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '청송군청'), 'https_www.cs.go.kr/open_contents/main/page.do?parm_menu_idx=15&prgm_id=00000017&code_idx=101014&str_url=BD_list', '청송군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '영양군청'), 'https_www.yyg.go.kr/open_contents/main/page.do?parm_menu_idx=23&prgm_id=00000017&code_idx=101014&str_url=BD_list', '영양군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '영덕군청'), 'http://www.yeongdeok.go.kr/open_contents/main/page.do?parm_menu_idx=16&prgm_id=00000017&code_idx=101014&str_url=BD_list', '영덕군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '청도군청'), 'http://www.cheongdo.go.kr/open_contents/main/page.do?parm_menu_idx=12&prgm_id=00000017&code_idx=101011&str_url=BD_list', '청도군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '고령군청'), 'https_www.goryeong.go.kr/open_contents/main/page.do?parm_menu_idx=14&prgm_id=00000017&code_idx=101011&str_url=BD_list', '고령군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '성주군청'), 'https_www.sj.go.kr/open_contents/main/page.do?parm_menu_idx=16&prgm_id=00000017&code_idx=101014&str_url=BD_list', '성주군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '칠곡군청'), 'https_www.chilgok.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '칠곡군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '예천군청'), 'http://www.ycg.kr/open.content/ko/page.do?parm_menu_idx=14&prgm_id=00000021&code_idx=101014&str_url=BD_list', '예천군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '봉화군청'), 'https_www.bonghwa.go.kr/open_contents/main/page.do?parm_menu_idx=13&prgm_id=00000017&code_idx=101014&str_url=BD_list', '봉화군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '울진군청'), 'https_www.uljin.go.kr/open_contents/main/page.do?parm_menu_idx=14&prgm_id=00000017&code_idx=101014&str_url=BD_list', '울진군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '울릉군청'), 'http://www.ulleung.go.kr/open_contents/main/page.do?parm_menu_idx=13&prgm_id=00000017&code_idx=101014&str_url=BD_list', '울릉군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '경상남도청'), 'http://www.gyeongnam.go.kr/index.gyeong?sub=02_01_01', '경상남도청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '창원시청'), 'https://www.changwon.go.kr/news/list.do?mId=0101010000', '창원시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '진주시청'), 'http://www.jinju.go.kr/01614/01617/01625.web', '진주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '통영시청'), 'https://www.tongyeong.go.kr/00001/00008/00013.web', '통영시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '사천시청'), 'http://www.sacheon.go.kr/news/00001/00002.web', '사천시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '김해시청'), 'http://www.gimhae.go.kr/01119/01122/01131.web', '김해시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '밀양시청'), 'http://www.miryang.go.kr/spp/board/list.do?board_id=bbs_0000006&menu_id=0101010000', '밀양시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '거제시청'), 'http://www.geoje.go.kr/index.geoje?menuCd=DOM_000000102001001000', '거제시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '양산시청'), 'http://www.yangsan.go.kr/portal/bbs/list.do?ptIdx=1&mId=0401010000', '양산시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '의령군청'), 'http://www.uiryeong.go.kr/index.uiryeong?menuCd=DOM_000000102001001000', '의령군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '함안군청'), 'http://www.haman.go.kr/01/01.web', '함안군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '창녕군청'), 'http://www.cng.go.kr/00001/00007/00030.web', '창녕군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '고성군청'), 'https://www.goseong.go.kr/index.goseong?menuCd=DOM_000000102001001000', '고성군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '남해군청'), 'http://www.namhae.go.kr/news/00001/00002.web', '남해군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '하동군청'), 'http://www.hadong.go.kr/00001/00007/00012.web', '하동군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '산청군청'), 'http://www.sancheong.go.kr/news/00001/00002.web', '산청군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '함양군청'), 'http://www.hygn.go.kr/00001/00007/00012.web', '함양군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '거창군청'), 'http://www.geochang.go.kr/news/board/list.do?board_id=notice&menu_id=0101010000', '거창군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '합천군청'), 'http://www.hc.go.kr/00001/00008/00013.web', '합천군청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '제주특별자치도청'), 'http://www.jeju.go.kr/news/news/news.htm', '제주특별자치도청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '제주시청'), 'http://www.jejusi.go.kr/news/news/news.htm', '제주시청 공지사항', true);
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, is_active)
VALUES ((SELECT site_id FROM source_sites WHERE name = '서귀포시청'), 'https://www.seogwipo.go.kr/info/news/notice.htm', '서귀포시청 공지사항', true);

COMMIT;