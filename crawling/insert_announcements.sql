INSERT INTO announcements (
    crawling_site_id, origin_url, title, content_hash, content_text, summary,
    location, thumbnail_url, posted_at, start_at, end_at,
    announcement_type, status, view_count
) VALUES
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574853', '호흡기감염병 예방을 위한 5대 예방수칙!(엘리베이터용)', 'b4d986c3d219a780df665a164bd1c0a7', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p></p>
<div style="background: #f1f1f1; padding: 10px; border: 1px dotted #dddddd; width: 98%; height: 200px; margin-bottom: 3px; overflow-y: auto;"><strong>[영상자막]</strong><br/>호흡기감염병 예방을 위한 5대 예방수칙!
<p>1. 기침예절! 휴지나 옷소매로 입과 코 가리고 증상이 있을 땐 마스크 착용<br/>2. 30초 이상, 흐르는 물에 비누로 손 씻기<br/>3. 손으로 눈, 코, 입 만지지 않기<br/>4. 실내 환기는 하루 3번 ~ 매회 10분 이상!<br/>5. 발열 및 호흡기 증상 시 의료기관 방문, 진료받기</p>
<p>호흡기 감염병 예방수칙, 모두의 건강을 위해 꼭 지킵시다!</p></div>
<p> </p>
<p><a href="//news.seoul.go.kr/welfare/files/2025/11/691285b084c120.38822818.zip" rel="noopener" target="_blank">☞호흡기감염병 예방수칙(엘리베이터용) 다운받기</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="호흡기감염병 예방을 위한 5대 예방수칙!
1. 기침예절, 마스크 착용 2. 손씻기 3. 손으로 눈,코,입 만지지 않기 4. 실내환기 하루 3번 5. 증상 시 의료기관 방문, 진료받기
호흡기 감염병 예방수칙, 모두의 건강을 위해 꼭 지킵시다!" data-img="" data-title="호흡기감염병 예방을 위한 5대 예방수칙!(엘리베이터용)" data-url="https://news.seoul.go.kr/welfare/?p=574853" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574853&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574853")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574853")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574853&amp;title=%ED%98%B8%ED%9D%A1%EA%B8%B0%EA%B0%90%EC%97%BC%EB%B3%91+%EC%98%88%EB%B0%A9%EC%9D%84+%EC%9C%84%ED%95%9C+5%EB%8C%80+%EC%98%88%EB%B0%A9%EC%88%98%EC%B9%99%21%28%EC%97%98%EB%A6%AC%EB%B2%A0%EC%9D%B4%ED%84%B0%EC%9A%A9%29")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574853"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574853"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574853"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574853"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/infection-quarantine-c1/infection-data-c1/infection-video-n1?queryString" title="영상자료">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '[영상자막] 호흡기감염병 예방을 위한 5대 예방수칙! 1. 기침예절! 휴지나 옷소매로 입과 코 가리고 증상이 있을 땐 마스크 착용 2. 30초 이상, 흐르는 물에 비누로 손 씻기 3. 손으로 눈, 코, 입 만지지 않기 4. 실내 환기는 하루 3번 ~ 매회 10분 이상! 5. 발열 및 호흡기 증상 시 의료기관 방문, 진료받기 호흡기 감염병 예방수칙, 모두의 ', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:41:15+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574844', '진드기매개감염병 예방을 위한 야외 활동 시 예방수칙(엘리베이터용)', '615045c9ddef96c750f3e8cdf32e99ff', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p></p>
<div style="background: #f1f1f1; padding: 10px; border: 1px dotted #dddddd; width: 98%; height: 200px; margin-bottom: 3px; overflow-y: auto;"><strong>[영상자막]</strong><br/>진드기매개감염병 야외 활동 시 예방수칙
<p>세균에 감염된 진드기에 물리면 중증열성혈소판감소증후군(SFTS), 라임병, 쯔쯔가무시증에 감염될 수 있어요</p>
<p>야외활동 시 긴 옷 착용, 피부 노출 최소화!<br/>진드기 기피제 사용하기!<br/>풀밭에 그냥 앉지 않기!<br/>야외 활동 후 옷 세탁은 필수!<br/>샤워 시 몸에 벌레 물린 상처 확인!<br/>감염 증상 시 의료기관 방문!</p>
<p>예방수칙만 잘 지키면, ''진드기'' 걱정 없어요!</p>
<p>문의 120 다산콜</p></div>
<p> </p>
<p><a href="//news.seoul.go.kr/welfare/files/2025/11/691283ee808aa3.84375970.zip" rel="noopener" target="_blank">☞진드기매개감염병 예방수칙 동영상(엘리베이터용) 다운받기</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="세균에 감염된 진드기에 물리면 중증열성혈소판감소증후군(SFTS), 라임병, 쯔쯔가무시증에 감염될 수 있어요
예방수칙만 잘 지키면, ''진드기'' 걱정 없어요!" data-img="" data-title="진드기매개감염병 예방을 위한 야외 활동 시 예방수칙(엘리베이터용)" data-url="https://news.seoul.go.kr/welfare/?p=574844" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574844&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574844")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574844")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574844&amp;title=%EC%A7%84%EB%93%9C%EA%B8%B0%EB%A7%A4%EA%B0%9C%EA%B0%90%EC%97%BC%EB%B3%91+%EC%98%88%EB%B0%A9%EC%9D%84+%EC%9C%84%ED%95%9C+%EC%95%BC%EC%99%B8+%ED%99%9C%EB%8F%99+%EC%8B%9C+%EC%98%88%EB%B0%A9%EC%88%98%EC%B9%99%28%EC%97%98%EB%A6%AC%EB%B2%A0%EC%9D%B4%ED%84%B0%EC%9A%A9%29")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574844"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574844"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574844"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574844"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/infection-quarantine-c1/infection-data-c1/infection-video-n1?queryString" title="영상자료">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '[영상자막] 진드기매개감염병 야외 활동 시 예방수칙 세균에 감염된 진드기에 물리면 중증열성혈소판감소증후군(SFTS), 라임병, 쯔쯔가무시증에 감염될 수 있어요 야외활동 시 긴 옷 착용, 피부 노출 최소화! 진드기 기피제 사용하기! 풀밭에 그냥 앉지 않기! 야외 활동 후 옷 세탁은 필수! 샤워 시 몸에 벌레 물린 상처 확인! 감염 증상 시 의료기관 방문! 예', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:32:12+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574840', '(새소식2025-99)(#남양주)''남양주왕숙 B-17 블록'' 서울시 장애인 기관추천 특별공급 안내', 'd9b6d9816a152db526d7bfe6a9660d63', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><span style="color: #0000ff;"><strong>필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). </strong></span><strong>단, 예비추천자는 재추천 제한기간의 적용을 받지 않음.</strong></p>
<p><strong>※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 <span style="background-color: #ffff99;">무주택으로 인정 요청하는 경우</span></strong><span style="color: #0000ff;">[<a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">(클릭)</a><a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">「주택공급에 관한 규칙」 제53조(주택소유 여부 판정기준) 증빙자료 안내 &lt; 복지 &lt; 서울특별시 (seoul.go.kr)]</a></span><strong> 따라 반드시 증빙자료 제출</strong></p>
<p>※ 세대구성원 전원의 최근 10년간 지방세 세목별 과세증명서<strong>(재산세 주택분)</strong>를 구비하여야 함(용도 : 무주택세대 구성원 기간 확인용)</p>
<p><strong>※ 기관추천 절차</strong></p>
<table>
<tbody>
<tr>
<td colspan="3">
<p><b>남양주왕숙 </b><b>B-17</b><b>블록</b></p>
</td>
</tr>
<tr>
<td>
<p><b>절차</b></p>
</td>
<td>
<p><b>일정</b></p>
</td>
<td>
<p><b>참고사항</b></p>
</td>
</tr>
<tr>
<td>
<p>1.주소지관할</p>
<p>동주민센터</p>
<p>방문 신청</p>
</td>
<td>
<p><b>11.17.(</b><b>월</b><b>)-11.19.(</b><b>수</b><b>)</b></p>
<p><b>15:00</b>까지</p>
<p>(주민센터 접수기준)</p>
</td>
<td>
<p>신청자격 : 서울시 등록 만 19세 이상 장애인으로 입주자모집공고일 현재 무주택 세대구성원이며, 서울시에 3개월 이상 계속 거주하고 있는 자</p>
</td>
</tr>
<tr>
<td>
<p>2. 입주자모집공고</p>
</td>
<td>
<p><b>11</b><b>월 말 </b>예정</p>
</td>
<td>
<p>분양 주택 홈페이지 및 LH청약플러스에서 확인 가능</p>
</td>
</tr>
<tr>
<td>
<p>3. 기관추천</p>
<p>포기서약서 제출</p>
</td>
<td>
<p><b>12.1.(</b><b>월</b><b>) 16:00</b>까지</p>
</td>
<td>
<p><u>주민센터 방문 혹은 </u><u>Fax </u><u>제출</u> (Fax : 02-768-8875)</p>
<p>[<b>발송 후 장애인자립지원과</b><b>(02-2133-9611)</b><b>로 유선 연락 필수</b>]</p>
<p>※입주자 모집공고 확인 후 신청의사 없어진 경우 제출</p>
</td>
</tr>
<tr>
<td>
<p>4. 추천자명단공고</p>
</td>
<td>
<p><b>12.3.(</b><b>수</b><b>) 16:00</b></p>
</td>
<td>
<p>추천자 개별통지 및 복지포털 홈페이지 게시</p>
<p>※서울복지포털 홈페이지 : http://wis.seoul.go.kr</p>
</td>
</tr>
<tr>
<td>
<p>5. 인터넷청약접수</p>
</td>
<td>
<p><b>12</b><b>월 중 </b>예정</p>
</td>
<td>
<p>LH청약플러스 홈페이지를 통한 인터넷 청약(공인인증서 필요)</p>
</td>
</tr>
<tr>
<td>
<p>6. 당첨자 발표일</p>
</td>
<td>
<p><b>12</b><b>월 중 </b>예정</p>
</td>
<td>
<p>LH청약플러스 홈페이지 통한 발표 (문의: 1600-1004)</p>
</td>
</tr>
</tbody>
</table>
<p><span><strong>•특별공급 기관추천 신청 자격</strong> : 1. 신청인(장애</span><span>인 본인)이 만 19세 이상 성년</span></p>
<p><span>                                      2. 신청인(장애인 본인)이 서울시에 3개월 이상 계속하여 거주하고 있는 자 </span></p>
<p><span>                                      3. 입주자모집공고일 현재 세대구성원 모두 무주택(주택공급에 관한 규칙 제2조4항, 제4조 5항, </span><span>제35조) 위 3가지 조건을 모두 충족한 자</span></p>
<p><strong>•특별공급 기관추천 선정 기준</strong> : 우선순위 배점기준표(첨부파일 붙임1 참고)에 의거하여 고득점자를 선정</p>
<p><strong>•구비서류</strong></p>
<table>
<tbody>
<tr>
<td> </td>
<td>구비서류</td>
</tr>
<tr>
<td style="text-align: left;">전체 신청자 구비서류</td>
<td style="text-align: left;">
<p>1. 첨부파일 붙임1 특별공급신청서류[특별공급 신청서, 장애인 특별공급 우선순위 배점기준표, 개인정보 동의서, 무주택서약서]</p>
<p>2. 주민등록표등본</p>
<p>3. 주민등록표초본</p>
<p>4. 가족관계증명서</p>
<p>5. 세대구성원 전원의 지방세 세목별 과세증명서[‘전국’단위/재산세(주택) 항목/최근10년치로 조회]</p>
<p>  ※주민센터에서 발급 가능, 위임하여 발급할 경우 <span style="font-size: 12px;">''위임장'' 및 ''위임한 자의 신분증과 도장'' 지참</span></p>
</td>
</tr>
<tr>
<td>해당자 구비서류</td>
<td>
<p style="text-align: left;">1. 첨부파일 붙임1 특별공급신청서류 中 위임장(배우자, 직계존비속에게 위임할 경우 필수 제출)</p>
<p style="text-align: left;">2. 등기사항증명서</p>
<p style="text-align: left;">    [<strong>지방세(주택분 재산세 항목) 납부자의 경우 필수 제출</strong>. 주택을 여러 번 매각한 경우 마지막에 매각한 주택에 대해서만 제출.]</p>
<p>    [주민센터 무인민원 발급기 통해 발급 가능한지 해당 주민센터 확인, 대법원인터넷등기소(http://www.iros.go.kr) 통한 온라인 발급 가능]</p>
</td>
</tr>
<tr>
<td style="text-align: left;"><strong>신청 포기자 구비서류</strong></td>
<td>
<p style="text-align: left;">1.<span> <strong>기관추천 포기 서약서 [<b>12.1.(</b><b>월</b><b>) 16:00</b>까지 </strong></span><span><strong>주민센터 제출 또는 Fax제출]</strong><br/></span><span>* <strong>팩스번호 : 02-768-8875 </strong> 발송 시 <strong>장애인자립지원과 유선 연락 필수(02-2133-7462)</strong></span></p>
</td>
</tr>
</tbody>
</table>
<p> </p>
<p><b><strong>※</strong> </b><b>특별공급 개요</b></p>
<p>- 특별공급 대상 : 남양주왕숙 B-17블록 (경기도 남양주시 남양주왕숙지구 B-17블록)</p>
<p>- 특별공급 세대 : 2세대 (서울시 고득점자 추천, 장애인 특별공급 배점 확인)</p>
<table>
<tbody>
<tr>
<td colspan="2">
<p><b>타입</b></p>
</td>
<td>
<p><b>74</b></p>
</td>
<td>
<p><b>84</b></p>
</td>
<td>
<p><b>합계</b></p>
</td>
</tr>
<tr>
<td rowspan="2">
<p><b>추천</b></p>
</td>
<td>
<p><b>확정</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>2</b></p>
</td>
</tr>
<tr>
<td>
<p><b>예비</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>10</b></p>
</td>
</tr>
</tbody>
</table>
<p>- 분양문의 :<strong><span style="background-color: #ffff00; color: #0000ff;"> 031-573-6424</span></strong></p>
<p> </p>
<p class="HStyle0"><strong><span style="line-height: 160%; letter-spacing: -0.05em; font-family: ''맑은 고딕''; font-size: 12pt; position: relative;">• 관련 문의 </span></strong></p>
<p><strong><span>   ※ 분양문의:<span style="background-color: #ffff00; color: #0000ff;"> 031-573-6424</span></span></strong><strong style="font-size: 12px;">(분양가격, 공급 일정, 계약금 등의 납부시기, 입주자에 대한 융자지원 내용 등 모든 주택 관련 문의)</strong></p>
<p><strong><span>   ※ 청약 관련 문의 : LH청약플러스</span></strong><strong><span> 콜센터(1600-1004) (기관추천 이후 청약 절차에 관한 모든 문의)</span></strong><span></span></p>
<p><span><strong>   ※ 기관추천 관련 문의 : 다산콜센터(02-120), </strong></span><span><strong>서울시청 상담지원관(02-2133-7462)</strong></span></p>
<p> </p>
<div>
<p><span><strong><em>※신청 시 유의사항 안내</em></strong></span></p>
<p><span>○ 7월부터 시행되는 ''장애인 특별공급 위임장 작성 가능 조건 및 무주택 기간 산정 변경 안내''를 확인부탁드립니다.</span></p>
<p><span>○ 장애인 특별공급 주의사항</span></p>
<p>당첨자 발표 이후라도 주택소유 여부, 수도권 거주요건, 재당첨 제한 등의 신청자격에대하여 확인한 결과 부적격자(공급대상에서 제외되는 자)로 판명되거나 당첨자 서류 제출일에 당첨자 서류를 제출하지 아니할 경우에는 불이익(계약체결 불가, 일정기간 입주자저축 사용 및 입주자선정 제한 등)을 받으니 반드시 입주자모집공고문의 신청 자격, 기준, 일정, 방법, 유의사항 등을 정확히 확인 후 신청하시기 바랍니다.(상세사항 붙임 안내문 참고 혹은<strong><span style="background-color: #ffff00; color: #0000ff;"> 031-573-6424</span></strong><span style="font-size: 12px;">전화 문의)</span></p>
<p><span>○ 최근 속칭 브로커(분양권 불법 명의대여 알선)에게 속아 일정 금액을 받고 분양권 명의를 대여해주는 사례가 있습니다.</span></p>
<p><span>     브로커는 물론 명의를 대여해주신 분들께서도 「주택법」 위반으로 처벌받을 수 있으니 주의하시기 바랍니다.</span></p>
<p><span>     불법 명의대여로 추천받은 사례가 발견되는 경우, 수사기관에 고발대상이 되며, 기관추천 기회가 박탈됨을 알려드립니다.</span></p>
<p><span>     불법 명의대여 신고 : <strong>서울시 장애인자립지원과 또는 서울시 민생사법경찰단(02-2133-8883)</strong></span></p>
</div>
<div>
<p><span>○ 기초수급, 차상위계층, 장애인연금 대상자는 분양권 계약 시, 정부 보조금이 중지될 수 있으니 이 점 고려하시어 신청해주시기 </span><span>바랍니다.</span></p>
<p>○ <strong><span style="background-color: #ffffff;">예비자 추첨방식 :</span></strong>기관추천 특별공급 당첨 대상자(확정자)가 청약 신청일에 신청을 하지 않은 경우와 특정유형의 특별공급에서 미달이 발생한 경우에 해당 물량은 <span style="text-decoration: underline;">기관추천 예비자와 전체 특별공급 신청자 중 낙첨자를 대상</span>으로 추첨의 방법으로 선정하게 됩니다.(관련 상세문의:<strong><span style="background-color: #ffff00; color: #0000ff;">1600-1004</span></strong>)</p>
<p><span>○ 임대주택 거주자는 분양권 계약 시 「주택공급에 관한 규칙」 개정(분양권은 주택소유자로 간주)으로 임대주택 거주자격이 박탈될 수 </span><span>있습니다.</span></p>
<p>○ 장애인 특별공급 기관추천은 ⌈주택공급에 관한 규칙⌋ 및 주관부처 유권해석에 따라 자격 요건을 판단합니다. 따라서 이에 해당하지 않는 것으로 판별될 경우 신청이 반려되거나 직권으로 정정될 수 있으니 이점 유의하시기 바랍니다.(주택공급에관한규칙 관련 문의:1599-0001)</p>
<p><span>○ 서울시 장애인 특별공급은 &lt;서울복지포털&gt; 홈페이지 공지를 통해 정확한 일정이 공고됩니다. </span></p>
<p><span>     <strong>특별공급 문자알리미 서비스는 통신상의 오류 등으로 발송되지 않더라도 법적인 효력이 없으니, </strong></span><strong>홈페이지를 통해 공지를 수시로 확인하여 주시기 바랍니다.</strong></p>
<p>붙임1.  <a href="//news.seoul.go.kr/welfare/files/2025/07/688821c986dcb0.64140675.zip" rel="noopener" target="_blank">특별공급 신청서류 및 배점기준표(2025)</a></p></div>
<p>붙임2. <a href="//news.seoul.go.kr/welfare/files/2025/11/691283ed9ffa70.47152544.hwp" rel="noopener" target="_blank"> 남양주왕숙 B-17블록 기관추천 안내문</a><a href="//news.seoul.go.kr/welfare/files/2025/08/68947eceb2d229.32831662.pdf" rel="noopener" target="_blank"></a></p>
<p>붙임3.  <a href="//news.seoul.go.kr/welfare/files/2025/06/6861e1bf6df0f6.13148985.hwpx" rel="noopener" target="_blank">구비서류 검토 및 우선순위 배점기준표 작성 유의사항</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="(새소식2025-99)(#남양주)''남양주왕숙 B-17 블록'' 서울시 장애인 기관추천 특별공급 안내" data-img="" data-title="(새소식2025-99)(#남양주)''남양주왕숙 B-17 블록'' 서울시 장애인 기관추천 특별공급 안내" data-url="https://news.seoul.go.kr/welfare/?p=574840" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574840&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574840")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574840")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574840&amp;title=%28%EC%83%88%EC%86%8C%EC%8B%9D2025-99%29%28%23%EB%82%A8%EC%96%91%EC%A3%BC%29%27%EB%82%A8%EC%96%91%EC%A3%BC%EC%99%95%EC%88%99+B-17+%EB%B8%94%EB%A1%9D%27+%EC%84%9C%EC%9A%B8%EC%8B%9C+%EC%9E%A5%EC%95%A0%EC%9D%B8+%EA%B8%B0%EA%B4%80%EC%B6%94%EC%B2%9C+%ED%8A%B9%EB%B3%84%EA%B3%B5%EA%B8%89+%EC%95%88%EB%82%B4")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574840"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574840"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574840"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574840"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/handicap-news_c1/news_handicap-news-n1?queryString" title="장애인복지소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). 단, 예비추천자는 재추천 제한기간의 적용을 받지 않음. ※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 무', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:34:15+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574865', '(일정변경)(#시흥)''시흥거모 엘가 로제비앙'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안내', '0bea70c2ce95fbbf5806a09c2fce55bb', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><span style="color: #0000ff;"><strong>시행사의 요청으로 ''시흥거모 엘가 로제비앙'' 장애인 특별공급 일정이 변경되었습니다.</strong></span></p>
<p><span style="color: #ff0000;"><strong>   ※ <span style="color: #ff0000;">신청일자</span></strong><span style="text-decoration: underline;"><span><b>[</b></span></span><u><b>11.3.(</b></u><u><b>월</b></u><u><b>)-11.5.(</b></u><u><b>수</b></u><u><b>) </b></u><u><b>15:00</b></u><u>까지 </u><span style="text-decoration: underline;"><span><b></b></span></span><span style="text-decoration: underline;"><span><strong>(</strong><b>주민센터</b></span><b> 접</b></span><u><b>수기준</b></u><u><b>)</b></u><b></b><strong><b>]</b></strong><strong>에는 변동이 없으니 착오 없으시길 바랍니다.</strong></span></p>
<p> </p>
<table>
<tbody>
<tr>
<td>
<p><strong><span style="color: #000000;"><span>''시흥거모 엘가 로제비앙</span></span></strong><strong><span style="color: #000000;"><span>''</span><span> 장애인 특별공급 일정 변경 안내</span></span></strong></p>
</td>
</tr>
</tbody>
</table>
<p>&lt; 다      음 &gt;</p>
<table>
<tbody>
<tr>
<td colspan="3">
<p><b>시흥거모 엘가 로제비앙</b></p>
</td>
</tr>
<tr>
<td>
<p>절차</p>
</td>
<td>
<p>기존</p>
</td>
<td>
<p><b>1</b><b>차 변경</b></p>
</td>
</tr>
<tr>
<td>
<p>1. 주소지 관할</p>
<p>동주민센터 방문 신청</p>
</td>
<td colspan="2">
<p>변동사항 없음</p>
<p><u><b>[</b></u><u><b>11.3.(</b></u><u><b>월</b></u><u><b>)-11.5.(</b></u><u><b>수</b></u><u><b>) </b></u><u><b>15:00</b></u><u>까지 </u><u>(</u><u>주민센터 접수기준</u><u>)</u><u><b>]</b></u></p>
</td>
</tr>
<tr>
<td>
<p>2. 입주자모집공고</p>
</td>
<td>
<p>11.14.(금)예정</p>
</td>
<td>
<p><u><b>11.28.(</b></u><u><b>금</b></u><u><b>)</b></u><u>예정</u></p>
</td>
</tr>
<tr>
<td>
<p>3. 기관추천</p>
<p>포기서약서 제출</p>
</td>
<td>
<p>11.17.(월) 16:00까지</p>
</td>
<td>
<p><u><b>12.1.(</b></u><u><b>월</b></u><u><b>) 16:00</b></u><u>까지</u></p>
</td>
</tr>
<tr>
<td>
<p>4.입주자모집공고변경에 따른 배점조정신청서 제출</p>
</td>
<td>
<p>-</p>
</td>
<td>
<p><u><b>12.1.(</b></u><u><b>월</b></u><u><b>) 16:00</b></u><u>까지</u></p>
</td>
</tr>
<tr>
<td>
<p>5. 추천자명단공고</p>
</td>
<td>
<p>11.19.(수) 16:00</p>
</td>
<td>
<p><u><b>12.3.(</b></u><u><b>수</b></u><u><b>) 16:00</b></u></p>
</td>
</tr>
<tr>
<td>
<p>6. 인터넷청약접수</p>
</td>
<td>
<p>11.24.(월) 예정</p>
</td>
<td>
<p><u><b>12.8.(</b></u><u><b>월</b></u><u><b>)</b></u> <u>예정</u></p>
</td>
</tr>
<tr>
<td>
<p>7. 당첨자 확인</p>
</td>
<td>
<p>12.2.(화) 예정</p>
</td>
<td>
<p><u><b>12.16.(</b></u><u><b>화</b></u><u><b>)</b></u> <u>예정</u></p>
</td>
</tr>
</tbody>
</table>
<div>
<p><span style="color: #ff0000;"><strong>   ※ 신청일자에는 변동이 없으니 착오 없으시길 바</strong></span><span style="color: #ff0000;"><strong>랍니다.</strong></span></p>
</div>
<p><strong><span>   ※ 분양문의 :</span>1551-1178<span></span><span>(분양가격, 공급 일정, 계약금 등의 납부시기, 입주자에 대한 융자지원 내용 등 모든 주택 관련 문의)</span></strong></p>
<p><strong><span>   ※ 청약 관련 문의 : 청약홈 콜센터(1644-7445) (기관추천 이후 청약 절차에 관한 모든 문의)</span></strong><span></span></p>
<p><span><strong>   ※ 기관추천 관련 문의 : 다산콜센터(02-120), </strong></span><span><strong>서울시청 상담지원관(02-2133-7462)</strong></span></p>
<p><strong><span>○ 상기 일정은 시행사의 사업 인허가 진행에 따라 변동 가능하며, 기타 자세한 사항은 시행사 콜센터(1551-1178)</span></strong><strong style="font-size: 12px;">를 통해 확인하시기 바랍니다.</strong></p>
<p><strong><span>○</span> 특별공급 문자 알리미 서비스와 확정자(또는 예비자)에게 송부되는 문자는 통신상의 오류 등으로 발송되지 않더라도 법적 효력이 발생하지 않습니다.</strong></p>
<p><strong><span>○</span> 특별공급 관련한 모든 일정 및 확정자 명단은 홈페이지 공고를 통해 확인하시기 바랍니다.</strong></p>
<p>감사합니다.</p>
<p> </p>
<p><span style="color: #000000;">붙임 1. <a href="//news.seoul.go.kr/welfare/files/2025/02/67a413a13b3ae2.33460837.hwp" rel="noopener" style="color: #000000;" target="_blank"> 기관추천 포기 서약서</a></span></p>
<p><span style="color: #000000;">붙임 2. <a href="//news.seoul.go.kr/welfare/files/2025/02/67a41423360949.69362462.hwp" rel="noopener" style="color: #000000;" target="_blank"> 입주자모집공고일 변경에 따른 배점 조정 신청서</a></span></p>
<p>붙임3. <a href="//news.seoul.go.kr/welfare/files/2025/11/691287d20f7060.70998820.pdf" rel="noopener" target="_blank">시흥거모 엘가 로제비앙 기관추천 특별공급 안내문</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="(일정변경)(#시흥)''시흥거모 엘가 로제비앙'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안내" data-img="" data-title="(일정변경)(#시흥)''시흥거모 엘가 로제비앙'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안내" data-url="https://news.seoul.go.kr/welfare/?p=574865" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574865&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574865")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574865")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574865&amp;title=%28%EC%9D%BC%EC%A0%95%EB%B3%80%EA%B2%BD%29%28%23%EC%8B%9C%ED%9D%A5%29%27%EC%8B%9C%ED%9D%A5%EA%B1%B0%EB%AA%A8+%EC%97%98%EA%B0%80+%EB%A1%9C%EC%A0%9C%EB%B9%84%EC%95%99%27+%EC%84%9C%EC%9A%B8%EC%8B%9C+%EC%9E%A5%EC%95%A0%EC%9D%B8+%EA%B8%B0%EA%B4%80%EC%B6%94%EC%B2%9C+%ED%8A%B9%EB%B3%84%EA%B3%B5%EA%B8%89+%EC%9D%BC%EC%A0%95+1%EC%B0%A8+%EB%B3%80%EA%B2%BD+%EC%95%88%EB%82%B4")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574865"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574865"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574865"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574865"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/handicap-news_c1/news_handicap-news-n1?queryString" title="장애인복지소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '시행사의 요청으로 ''시흥거모 엘가 로제비앙'' 장애인 특별공급 일정이 변경되었습니다. ※ 신청일자 [ 11.3.( 월 )-11.5.( 수 ) 15:00 까지 ( 주민센터 접 수기준 ) ] 에는 변동이 없으니 착오 없으시길 바랍니다. ''시흥거모 엘가 로제비앙 '' 장애인 특별공급 일정 변경 안내 < 다 음 > 시흥거모 엘가 로제비앙 절차 기존 1 차 변경 1. ', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:48:48+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574870', '(일정변경)(#의왕)''의왕시청역 SK VIEW 아이파크'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안...', 'f2ee88becfc873943d2b734b55da47f5', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><span style="color: #0000ff;"><strong>시행사의 요청으로 ''의왕시청역 SK VIEW 아이파크'' 장애인 특별공급 일정이 변경되었습니다.</strong></span></p>
<p><span style="color: #ff0000;"><strong>   ※ 신청<span style="color: #ff0000;">일자</span></strong><span style="text-decoration: underline;"><b>[</b></span><u><b>11.6.(</b></u><u><b>목</b></u><u><b>)-11.10.(</b></u><u><b>월</b></u><u><b>) </b></u><u><b>1</b></u><u><b>5:00</b></u><u>까지</u><span style="text-decoration: underline;"><b></b></span><span style="text-decoration: underline;"><strong>(</strong><b>주민센터</b><b> 접</b></span><u><b>수기준</b></u><u><b>)</b></u><b></b><strong><b>]</b></strong><strong>에는 변동이 없으니 착오 없으시길 바랍니다.</strong></span></p>
<p> </p>
<table>
<tbody>
<tr>
<td>
<p><strong><span style="color: #000000;"><span>''의왕시청역 SK VIEW 아이파크</span></span></strong><strong><span style="color: #000000;"><span>''</span><span> 장애인 특별공급 일정 변경 안내</span></span></strong></p>
</td>
</tr>
</tbody>
</table>
<p>&lt; 다      음 &gt;</p>
<table>
<tbody>
<tr>
<td colspan="3">
<p><b>의왕시청역 </b><b>SK VIEW </b><b>아이파크</b></p>
</td>
</tr>
<tr>
<td>
<p>절차</p>
</td>
<td>
<p>기존</p>
</td>
<td>
<p><b>1</b><b>차 변경</b></p>
</td>
</tr>
<tr>
<td>
<p>1. 주소지 관할</p>
<p>동주민센터 방문 신청</p>
</td>
<td colspan="2">
<p>변동사항 없음</p>
<p><u><b>[</b></u><u><b>11.6.(</b></u><u><b>목</b></u><u><b>)-11.10.(</b></u><u><b>월</b></u><u><b>) </b></u><u><b>1</b></u><u><b>5:00</b></u><u>까지</u><u>(</u><u>주민센터 접수기준</u><u>)</u><u><b>]</b></u></p>
</td>
</tr>
<tr>
<td>
<p>2. 입주자모집공고</p>
</td>
<td>
<p>11.14.(금)예정</p>
</td>
<td>
<p><u><b>11.21.(</b></u><u><b>금</b></u><u><b>)</b></u><u>예정</u></p>
</td>
</tr>
<tr>
<td>
<p>3. 기관추천</p>
<p>포기서약서 제출</p>
</td>
<td>
<p>11.17.(월) 16:00까지</p>
</td>
<td>
<p><u><b>11.24.(</b></u><u><b>월</b></u><u><b>) 16:00</b></u><u>까지</u></p>
</td>
</tr>
<tr>
<td>
<p>4.입주자모집공고변경에 따른 배점조정신청서 제출</p>
</td>
<td>
<p>-</p>
</td>
<td>
<p><u><b>11.24.(</b></u><u><b>월</b></u><u><b>) 16:00</b></u><u>까지</u></p>
</td>
</tr>
<tr>
<td>
<p>5. 추천자명단공고</p>
</td>
<td>
<p>11.19.(수) 16:00</p>
</td>
<td>
<p><u><b>11.26.(</b></u><u><b>수</b></u><u><b>) 16:00</b></u></p>
</td>
</tr>
<tr>
<td>
<p>6. 인터넷청약접수</p>
</td>
<td>
<p>11.24.(월) 예정</p>
</td>
<td>
<p><u><b>12.1.(</b></u><u><b>월</b></u><u><b>)</b></u> <u>예정</u></p>
</td>
</tr>
<tr>
<td>
<p>7. 당첨자 확인</p>
</td>
<td>
<p>12.3.(수) 예정</p>
</td>
<td>
<p><u><b>12.10.(</b></u><u><b>수</b></u><u><b>)</b></u> <u>예정</u></p>
</td>
</tr>
</tbody>
</table>
<div>
<p><span style="color: #ff0000;"><strong>   ※ 신청일자에는 변동이 없으니 착오 없으시길 바</strong></span><span style="color: #ff0000;"><strong>랍니다.</strong></span></p>
</div>
<p><strong><span>   ※ 분양문의 :</span></strong> <strong>031-427-1912(분양가격, 공<span>급 일정, 계약금 등의 납부시기, 입주자에 대한 융자지원 내용 등 모든 주택 관련 문의)</span></strong></p>
<p><strong><span>   ※ 청약 관련 문의 : 청약홈 콜센터(1644-7445) (기관추천 이후 청약 절차에 관한 모든 문의)</span></strong><span></span></p>
<p><span><strong>   ※ 기관추천 관련 문의 : 다산콜센터(02-120), </strong></span><span><strong>서울시청 상담지원관(02-2133-7462)</strong></span></p>
<p><strong><span>○ 상기 일정은 시행사의 사업 인허가 진행에 따라 변동 가능하며, 기타 자세한 사항은 시행사 콜센터(031-427-1912)</span></strong><strong style="font-size: 12px;">를 통해 확인하시기 바랍니다.</strong></p>
<p><strong><span>○</span> 특별공급 문자 알리미 서비스와 확정자(또는 예비자)에게 송부되는 문자는 통신상의 오류 등으로 발송되지 않더라도 법적 효력이 발생하지 않습니다.</strong></p>
<p><strong><span>○</span> 특별공급 관련한 모든 일정 및 확정자 명단은 홈페이지 공고를 통해 확인하시기 바랍니다.</strong></p>
<p>감사합니다.</p>
<p> </p>
<p><span style="color: #000000;">붙임 1. <a href="//news.seoul.go.kr/welfare/files/2025/02/67a413a13b3ae2.33460837.hwp" rel="noopener" style="color: #000000;" target="_blank"> 기관추천 포기 서약서</a></span></p>
<p><span style="color: #000000;">붙임 2. <a href="//news.seoul.go.kr/welfare/files/2025/02/67a41423360949.69362462.hwp" rel="noopener" style="color: #000000;" target="_blank"> 입주자모집공고일 변경에 따른 배점 조정 신청서</a></span></p>
<p>붙임3.  <a href="//news.seoul.go.kr/welfare/files/2025/11/6912890acbe5a1.26467834.pdf" rel="noopener" target="_blank">의왕시청역 SK VIEW IPARK_기관추천특별공급안내문</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="(일정변경)(#의왕)''의왕시청역 SK VIEW 아이파크'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안내" data-img="" data-title="(일정변경)(#의왕)''의왕시청역 SK VIEW 아이파크'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안내" data-url="https://news.seoul.go.kr/welfare/?p=574870" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574870&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574870")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574870")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574870&amp;title=%28%EC%9D%BC%EC%A0%95%EB%B3%80%EA%B2%BD%29%28%23%EC%9D%98%EC%99%95%29%27%EC%9D%98%EC%99%95%EC%8B%9C%EC%B2%AD%EC%97%AD+SK+VIEW+%EC%95%84%EC%9D%B4%ED%8C%8C%ED%81%AC%27+%EC%84%9C%EC%9A%B8%EC%8B%9C+%EC%9E%A5%EC%95%A0%EC%9D%B8+%EA%B8%B0%EA%B4%80%EC%B6%94%EC%B2%9C+%ED%8A%B9%EB%B3%84%EA%B3%B5%EA%B8%89+%EC%9D%BC%EC%A0%95+1%EC%B0%A8+%EB%B3%80%EA%B2%BD+%EC%95%88%EB%82%B4")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574870"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574870"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574870"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574870"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/handicap-news_c1/news_handicap-news-n1?queryString" title="장애인복지소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '시행사의 요청으로 ''의왕시청역 SK VIEW 아이파크'' 장애인 특별공급 일정이 변경되었습니다. ※ 신청 일자 [ 11.6.( 목 )-11.10.( 월 ) 1 5:00 까지 ( 주민센터 접 수기준 ) ] 에는 변동이 없으니 착오 없으시길 바랍니다. ''의왕시청역 SK VIEW 아이파크 '' 장애인 특별공급 일정 변경 안내 < 다 음 > 의왕시청역 SK VIEW ', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:54:18+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574858', '(새소식2025-100)(#수원)''서수원 에피트 센트럴마린'' 서울시 장애인 특별공급 기관추천 안내', '9aa9fa785b7a4f8643cd709025927230', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><span style="color: #0000ff;"><strong>필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). </strong></span><strong>단, 예비추천자는 재추천 제한기간의 적용을 받지 않음.</strong></p>
<p><strong>※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 <span style="background-color: #ffff99;">무주택으로 인정 요청하는 경우</span></strong><span style="color: #0000ff;">[<a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">(클릭)</a><a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">「주택공급에 관한 규칙」 제53조(주택소유 여부 판정기준) 증빙자료 안내 &lt; 복지 &lt; 서울특별시 (seoul.go.kr)]</a></span><strong> 따라 반드시 증빙자료 제출</strong></p>
<p>※ 세대구성원 전원의 최근 10년간 지방세 세목별 과세증명서<strong>(재산세 주택분)</strong>를 구비하여야 함(용도 : 무주택세대 구성원 기간 확인용)</p>
<p><strong>※ 기관추천 절차</strong></p>
<table>
<tbody>
<tr>
<td colspan="3">
<p><b>서수원 에피트 센트럴마크</b></p>
</td>
</tr>
<tr>
<td>
<p><b>절차</b></p>
</td>
<td>
<p><b>일정</b></p>
</td>
<td>
<p><b>참고사항</b></p>
</td>
</tr>
<tr>
<td>
<p>1.주소지관할</p>
<p>동주민센터</p>
<p>방문 신청</p>
</td>
<td>
<p><b>11.17.(</b><b>월</b><b>)-11.19.(</b><b>수</b><b>)</b></p>
<p><b>15:00</b>까지</p>
<p>(주민센터 접수기준)</p>
</td>
<td>
<p>신청자격 : 서울시 등록 만 19세 이상 장애인으로 입주자모집공고일 현재 무주택 세대구성원이며, 서울시에 3개월 이상 계속 거주하고 있는 자</p>
</td>
</tr>
<tr>
<td>
<p>2. 입주자모집공고</p>
</td>
<td>
<p><b>11.28.(</b><b>금</b><b>) </b>예정</p>
</td>
<td>
<p>분양 주택 홈페이지 및 청약홈에서 확인 가능</p>
</td>
</tr>
<tr>
<td>
<p>3. 기관추천</p>
<p>포기서약서 제출</p>
</td>
<td>
<p><b>12.1.(</b><b>월</b><b>) 16:00</b>까지</p>
</td>
<td>
<p><u>주민센터 방문 혹은 </u><u>Fax </u><u>제출</u> (Fax : 02-768-8875)</p>
<p>[<b>발송 후 장애인자립지원과</b><b>(02-2133-9611)</b><b>로 유선 연락 필수</b>]</p>
<p>※입주자 모집공고 확인 후 신청의사 없어진 경우 제출</p>
</td>
</tr>
<tr>
<td>
<p>4. 추천자명단공고</p>
</td>
<td>
<p><b>12.3.(</b><b>수</b><b>) 16:00</b></p>
</td>
<td>
<p>추천자 개별통지 및 복지포털 홈페이지 게시</p>
<p>※서울복지포털 홈페이지 : http://wis.seoul.go.kr</p>
</td>
</tr>
<tr>
<td>
<p>5. 인터넷청약접수</p>
</td>
<td>
<p><b>12.8.(</b><b>월</b><b>) </b>예정</p>
</td>
<td>
<p>청약홈 홈페이지를 통한 인터넷 청약(공인인증서 필요)</p>
</td>
</tr>
<tr>
<td>
<p>6. 당첨자 발표일</p>
</td>
<td>
<p><b>M1: 12.17.(</b><b>수</b><b>),</b></p>
<p><b>M2: 12.6.(</b><b>화</b><b>) </b><b>예정</b></p>
</td>
<td>
<p>청약홈 홈페이지 통한 발표 (문의: 1644-7445)</p>
</td>
</tr>
</tbody>
</table>
<p><span><strong>•특별공급 기관추천 신청 자격</strong> : 1. 신청인(장애</span><span>인 본인)이 만 19세 이상 성년</span></p>
<p><span>                                      2. 신청인(장애인 본인)이 서울시에 3개월 이상 계속하여 거주하고 있는 자 </span></p>
<p><span>                                      3. 입주자모집공고일 현재 세대구성원 모두 무주택(주택공급에 관한 규칙 제2조4항, 제4조 5항, </span><span>제35조) 위 3가지 조건을 모두 충족한 자</span></p>
<p><strong>•특별공급 기관추천 선정 기준</strong> : 우선순위 배점기준표(첨부파일 붙임1 참고)에 의거하여 고득점자를 선정</p>
<p><strong>•구비서류</strong></p>
<table>
<tbody>
<tr>
<td> </td>
<td>구비서류</td>
</tr>
<tr>
<td style="text-align: left;">전체 신청자 구비서류</td>
<td style="text-align: left;">
<p>1. 첨부파일 붙임1 특별공급신청서류[특별공급 신청서, 장애인 특별공급 우선순위 배점기준표, 개인정보 동의서, 무주택서약서]</p>
<p>2. 주민등록표등본</p>
<p>3. 주민등록표초본</p>
<p>4. 가족관계증명서</p>
<p>5. 세대구성원 전원의 지방세 세목별 과세증명서[‘전국’단위/재산세(주택) 항목/최근10년치로 조회]</p>
<p>  ※주민센터에서 발급 가능, 위임하여 발급할 경우 <span style="font-size: 12px;">''위임장'' 및 ''위임한 자의 신분증과 도장'' 지참</span></p>
</td>
</tr>
<tr>
<td>해당자 구비서류</td>
<td>
<p style="text-align: left;">1. 첨부파일 붙임1 특별공급신청서류 中 위임장(배우자, 직계존비속에게 위임할 경우 필수 제출)</p>
<p style="text-align: left;">2. 등기사항증명서</p>
<p style="text-align: left;">    [<strong>지방세(주택분 재산세 항목) 납부자의 경우 필수 제출</strong>. 주택을 여러 번 매각한 경우 마지막에 매각한 주택에 대해서만 제출.]</p>
<p>    [주민센터 무인민원 발급기 통해 발급 가능한지 해당 주민센터 확인, 대법원인터넷등기소(http://www.iros.go.kr) 통한 온라인 발급 가능]</p>
</td>
</tr>
<tr>
<td style="text-align: left;"><strong>신청 포기자 구비서류</strong></td>
<td>
<p style="text-align: left;">1.<span> <strong>기관추천 포기 서약서 [<b>12.1.(</b><b>월</b><b>) 16:00</b>까지 </strong></span><span><strong>주민센터 제출 또는 Fax제출]</strong><br/></span><span>* <strong>팩스번호 : 02-768-8875 </strong> 발송 시 <strong>장애인자립지원과 유선 연락 필수(02-2133-7462)</strong></span></p>
</td>
</tr>
</tbody>
</table>
<p> </p>
<p><b><strong>※</strong> </b><b>특별공급 개요</b></p>
<p>- 특별공급 대상 : 서수원 에피트 센트럴마크 (경기도 수원시 권선구 당수동 3001, 3002번지 일원)</p>
<p>- 특별공급 세대 : 3세대 (서울시 고득점자 추천, 장애인 특별공급 배점 확인)</p>
<table>
<tbody>
<tr>
<td colspan="2">
<p><b>블록</b></p>
</td>
<td>
<p><b>M1</b></p>
</td>
<td colspan="2">
<p><b>M2</b></p>
</td>
<td rowspan="2">
<p><b>합계</b></p>
</td>
</tr>
<tr>
<td colspan="2">
<p><b>타입</b></p>
</td>
<td>
<p><b>74</b></p>
</td>
<td>
<p><b>74</b></p>
</td>
<td>
<p><b>84A</b></p>
</td>
</tr>
<tr>
<td rowspan="2">
<p><b>추천</b></p>
</td>
<td>
<p><b>확정</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>3</b></p>
</td>
</tr>
<tr>
<td>
<p><b>예비</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>15</b></p>
</td>
</tr>
</tbody>
</table>
<p>- 분양문의 :<strong><span style="background-color: #ffff00; color: #0000ff;"> 1899-2888</span></strong></p>
<p> </p>
<p class="HStyle0"><strong><span style="line-height: 160%; letter-spacing: -0.05em; font-family: ''맑은 고딕''; font-size: 12pt; position: relative;">• 관련 문의 </span></strong></p>
<p><strong><span>   ※ 분양문의:<span style="background-color: #ffff00; color: #0000ff;"> 1899-2888</span></span></strong><strong style="font-size: 12px;">(분양가격, 공급 일정, 계약금 등의 납부시기, 입주자에 대한 융자지원 내용 등 모든 주택 관련 문의)</strong></p>
<p><strong><span>   ※ 청약 관련 문의 : 청약홈 콜센터(1644-7445) (기관추천 이후 청약 절차에 관한 모든 문의)</span></strong><span></span></p>
<p><span><strong>   ※ 기관추천 관련 문의 : 다산콜센터(02-120), </strong></span><span><strong>서울시청 상담지원관(02-2133-7462)</strong></span></p>
<p> </p>
<div>
<p><span><strong><em>※신청 시 유의사항 안내</em></strong></span></p>
<p><span>○ 7월부터 시행되는 ''장애인 특별공급 위임장 작성 가능 조건 및 무주택 기간 산정 변경 안내''를 확인부탁드립니다.</span></p>
<p><span>○ 장애인 특별공급 주의사항</span></p>
<p>당첨자 발표 이후라도 주택소유 여부, 수도권 거주요건, 재당첨 제한 등의 신청자격에대하여 확인한 결과 부적격자(공급대상에서 제외되는 자)로 판명되거나 당첨자 서류 제출일에 당첨자 서류를 제출하지 아니할 경우에는 불이익(계약체결 불가, 일정기간 입주자저축 사용 및 입주자선정 제한 등)을 받으니 반드시 입주자모집공고문의 신청 자격, 기준, 일정, 방법, 유의사항 등을 정확히 확인 후 신청하시기 바랍니다.(상세사항 붙임 안내문 참고 혹은<strong><span style="background-color: #ffff00; color: #0000ff;"> 1899-2888</span></strong><span style="font-size: 12px;">전화 문의)</span></p>
<p><span>○ 최근 속칭 브로커(분양권 불법 명의대여 알선)에게 속아 일정 금액을 받고 분양권 명의를 대여해주는 사례가 있습니다.</span></p>
<p><span>     브로커는 물론 명의를 대여해주신 분들께서도 「주택법」 위반으로 처벌받을 수 있으니 주의하시기 바랍니다.</span></p>
<p><span>     불법 명의대여로 추천받은 사례가 발견되는 경우, 수사기관에 고발대상이 되며, 기관추천 기회가 박탈됨을 알려드립니다.</span></p>
<p><span>     불법 명의대여 신고 : <strong>서울시 장애인자립지원과 또는 서울시 민생사법경찰단(02-2133-8883)</strong></span></p>
</div>
<div>
<p><span>○ 기초수급, 차상위계층, 장애인연금 대상자는 분양권 계약 시, 정부 보조금이 중지될 수 있으니 이 점 고려하시어 신청해주시기 </span><span>바랍니다.</span></p>
<p>○ <strong><span style="background-color: #ffffff;">예비자 추첨방식 :</span></strong>기관추천 특별공급 당첨 대상자(확정자)가 청약 신청일에 신청을 하지 않은 경우와 특정유형의 특별공급에서 미달이 발생한 경우에 해당 물량은 <span style="text-decoration: underline;">기관추천 예비자와 전체 특별공급 신청자 중 낙첨자를 대상</span>으로 추첨의 방법으로 선정하게 됩니다.(관련 상세문의:<strong><span style="background-color: #ffff00; color: #0000ff;">1644-7445</span></strong>)</p>
<p><span>○ 임대주택 거주자는 분양권 계약 시 「주택공급에 관한 규칙」 개정(분양권은 주택소유자로 간주)으로 임대주택 거주자격이 박탈될 수 </span><span>있습니다.</span></p>
<p>○ 장애인 특별공급 기관추천은 ⌈주택공급에 관한 규칙⌋ 및 주관부처 유권해석에 따라 자격 요건을 판단합니다. 따라서 이에 해당하지 않는 것으로 판별될 경우 신청이 반려되거나 직권으로 정정될 수 있으니 이점 유의하시기 바랍니다.(주택공급에관한규칙 관련 문의:1599-0001)</p>
<p><span>○ 서울시 장애인 특별공급은 &lt;서울복지포털&gt; 홈페이지 공지를 통해 정확한 일정이 공고됩니다. </span></p>
<p><span>     <strong>특별공급 문자알리미 서비스는 통신상의 오류 등으로 발송되지 않더라도 법적인 효력이 없으니, </strong></span><strong>홈페이지를 통해 공지를 수시로 확인하여 주시기 바랍니다.</strong></p>
<p>붙임1.  <a href="//news.seoul.go.kr/welfare/files/2025/07/688821c986dcb0.64140675.zip" rel="noopener" target="_blank">특별공급 신청서류 및 배점기준표(2025)</a></p></div>
<p>붙임2. <a href="//news.seoul.go.kr/welfare/files/2025/11/691285a7d9d719.74707776.hwp" rel="noopener" target="_blank"> 서수원 에피트 센트럴마크_기관추천 특별공급 안내문</a><a href="//news.seoul.go.kr/welfare/files/2025/08/68947eceb2d229.32831662.pdf" rel="noopener" target="_blank"></a></p>
<p>붙임3.  <a href="//news.seoul.go.kr/welfare/files/2025/06/6861e1bf6df0f6.13148985.hwpx" rel="noopener" target="_blank">구비서류 검토 및 우선순위 배점기준표 작성 유의사항</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="(새소식2025-100)(#수원)''서수원 에피트 센트럴마린'' 서울시 장애인 특별공급 기관추천 안내" data-img="" data-title="(새소식2025-100)(#수원)''서수원 에피트 센트럴마린'' 서울시 장애인 특별공급 기관추천 안내" data-url="https://news.seoul.go.kr/welfare/?p=574858" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574858&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574858")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574858")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574858&amp;title=%28%EC%83%88%EC%86%8C%EC%8B%9D2025-100%29%28%23%EC%88%98%EC%9B%90%29%27%EC%84%9C%EC%88%98%EC%9B%90+%EC%97%90%ED%94%BC%ED%8A%B8+%EC%84%BC%ED%8A%B8%EB%9F%B4%EB%A7%88%EB%A6%B0%27+%EC%84%9C%EC%9A%B8%EC%8B%9C+%EC%9E%A5%EC%95%A0%EC%9D%B8+%ED%8A%B9%EB%B3%84%EA%B3%B5%EA%B8%89+%EA%B8%B0%EA%B4%80%EC%B6%94%EC%B2%9C+%EC%95%88%EB%82%B4")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574858"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574858"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574858"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574858"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/handicap-news_c1/news_handicap-news-n1?queryString" title="장애인복지소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). 단, 예비추천자는 재추천 제한기간의 적용을 받지 않음. ※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 무', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:42:03+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/citybuild/archives/529624', '2025년 대상지 공모형 민간투자사업(민관동행사업) 공모 공고', 'a4d0bfd326ae4bd75937f4a48359f140', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><img alt="사본 -251102-민관동행사업-기획제안공모-포스터-시안02 (1)" class="alignnone size-full wp-image-529627" decoding="async" fetchpriority="high" height="1684" sizes="(max-width: 1191px) 100vw, 1191px" src="//news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924.jpg" srcset="https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924.jpg 1191w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-212x300.jpg 212w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-724x1024.jpg 724w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-141x200.jpg 141w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-768x1086.jpg 768w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-1086x1536.jpg 1086w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-55x78.jpg 55w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-152x215.jpg 152w" width="1191"/></p>
<p> </p>
<p>서울시는 저이용 시유지에 민간의 창의성과 자본을 결합하여 시 재정 부담 없이 사회기반시설을 공급하는</p>
<p><b>2025년 ''대상지 공모형 민간투자사업(민관동행사업)''</b> 공모를 11월 11일(화) 공고합니다.</p>
<p> </p>
<p>본 사업은 「사회기반시설에 대한 민간투자법」을 근거로 하는 혁신적인 사업 방식으로</p>
<p>저이용 공공자원을 시민 편익 중심의 복합 거점으로 전환하는 것을 목표로 합니다.</p>
<p> </p>
<p>특히 이번 공모는 초고령사회에 대응하는 ''9988 서울 프로젝트''의 일환으로 <b>중산층 시니어주택</b>을 공급하고</p>
<p><b>어린이 특화 복합문화시설</b>을 도입하여 육아를 지원하는 데 중점을 둡니다.</p>
<p> </p>
<p>세부사항은 서울시 ''프로젝트서울'' 홈페이지(<a href="https://project.seoul.go.kr/">project.seoul.go.kr</a>)에 게시된 공모지침을 통해 확인할 수 있습니다.</p>
<p>창의적인 아이디어를 가진 민간 사업자 여러분의 많은 관심과 참여 바랍니다.</p>
<h5> </h5>
<h3><strong>♦ 공모 개요</strong></h3>
<p> </p>
<ul>
<li>
<p><b>공 모 명:</b> 2025년 ''대상지 공모형 민간투자사업(민관동행사업)'' 공모</p>
</li>
<li>
<p><b>사업 방식:</b> 생활SOC 중심의 수익형 민자사업(BTO)</p>
</li>
<li>
<p><b>주요 내용</b></p>
<ul>
<li>
<p>저이용 시유지를 활용한 시민 편익 중심의 복합 거점 조성</p>
</li>
<li>
<p>중산층 시니어주택, 어린이 특화 복합문화시설 등 정책적 사회기반시설 공급</p>
</li>
<li>
<p>지역사회와 개발이익을 공유하는 ''지역 상생리츠(REITs)'' 방식 제안 가능</p>
</li>
</ul>
</li>
</ul>
<h3> </h3>
<h3><strong>♦</strong><strong> 주요 공모 일정</strong></h3>
<p> </p>
<ul>
<li>
<p><b>공모 공고:</b> 2025. 11. 11.(화)</p>
</li>
<li>
<p><b>참가 등록:</b> 2025. 11. 11.(화) 09:00  ~ 11. 21.(금) 17:00까지</p>
</li>
<li>
<p><b>사업설명회:</b> 2025. 11. 17.(월) (※ 세부 시간 및 장소는 공모지침 참고)</p>
</li>
<li>
<p><b>제안서 접수:</b> 2026. 1. 9.(금) 17:00까지</p>
</li>
<li>
<p><b>우수제안자 선정:</b> 2026년 2월 중 (예정)</p>
</li>
</ul>
<p> </p>
<p> </p>
<p> </p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="2025년 대상지 공모형 민간투자사업(민관동행사업) 공모 공고" data-img="" data-title="2025년 대상지 공모형 민간투자사업(민관동행사업) 공모 공고" data-url="https://news.seoul.go.kr/citybuild/?p=529624" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fcitybuild%2F%3Fp%3D529624&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fcitybuild%2F%3Fp%3D529624")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fcitybuild%2F%3Fp%3D529624")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fcitybuild%2F%3Fp%3D529624&amp;title=2025%EB%85%84+%EB%8C%80%EC%83%81%EC%A7%80+%EA%B3%B5%EB%AA%A8%ED%98%95+%EB%AF%BC%EA%B0%84%ED%88%AC%EC%9E%90%EC%82%AC%EC%97%85%28%EB%AF%BC%EA%B4%80%EB%8F%99%ED%96%89%EC%82%AC%EC%97%85%29+%EA%B3%B5%EB%AA%A8+%EA%B3%B5%EA%B3%A0")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/citybuild/?p=529624"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="529624"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/citybuild/archives/529624"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/citybuild/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/citybuild/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="23"/>
<input name="post_id" type="hidden" value="529624"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '서울시는 저이용 시유지에 민간의 창의성과 자본을 결합하여 시 재정 부담 없이 사회기반시설을 공급하는 2025년 ''대상지 공모형 민간투자사업(민관동행사업)'' 공모를 11월 11일(화) 공고합니다. 본 사업은 「사회기반시설에 대한 민간투자법」을 근거로 하는 혁신적인 사업 방식으로 저이용 공공자원을 시민 편익 중심의 복합 거점으로 전환하는 것을 목표로 합니다. ', '1100000000', 'https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924.jpg', '2025-11-11 09:15:34+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/env/archives/565246', '2026 서울국제정원박람회, 서울다움 담은 작가정원 국제 공모', '3afd4c56bcdad123a0b91a4c8deea9e3', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<div class="hwp-wrap">
<p class="hwp-sub">- ‘2026 서울국제정원박람회’ 대표할 작가정원 5개소 국제공모 …12.5.~12.8. 접수</p>
<p class="hwp-sub">- 국내외 전문가 대상 정원작품 모집…서울숲 일대 존치정원으로 지속가능성 강조</p>
<p class="hwp-sub">- 공모주제 ‘서울류(流)-The Wave of Seoul’로 K문화 선도하는 ‘서울다움’을 정원으로 표현</p>
<p class="hwp-sub">- 2026 박람회는 서울숲 일대에서 26년 5~10월 개최…매헌시민의숲 가을 행사도</p>
<p class="hwp-sub">- K컬처 콘텐츠 기반 스토리가 있는 예술정원…자연과 도시문화 공존하는 정원도시 서울</p>
<p class="hwp-link-show display-none"><a class="hwp-link pc" href="#"><img alt="내 손안에 서울 관련 컨텐츠 보러가기→" decoding="async" src="//news.seoul.go.kr/welfare/wp-content/mobile-themes/seoul/images/ico/icon-link-pc.png"/></a> <a class="hwp-link mo" href="#"><img alt="내 손안에 서울 관련 컨텐츠 보러가기→" decoding="async" src="//news.seoul.go.kr/welfare/wp-content/mobile-themes/seoul/images/ico/icon-link-mo.png"/></a></p>
</div>
<p class="newsTitle"><strong>□ 서울시는 25.12월 8일(월)까지 ‘2026 서울국제정원박람회(이하 2026 정원박람회)’의 작가정원 5개 작품에 대한 국제공모를 진행하고, ‘서울류(流)-The Wave of Seoul’을 주제로 한류를 넘어 ‘서울다움’을 보여줄 정원 작품을 찾는다.</strong></p>
<p class="newsCont">○ 서울국제정원박람회는 서울의 공원·녹지 공간에 수준 높은 정원을 조성해 경관을 재창조하고 하고 정원문화를 확산시키는 ‘정원도시 서울’ 대표 행사다.</p>
<p class="newsTitle"><strong>□ 2026 정원박람회는 26년 5월 1일부터 10월 27일까지(180일간) 서울숲 일대에서 ‘Seoul, Green Culture’를 주제로 펼쳐진다. 시는 2024년 뚝섬한강공원과 2025년 보라매공원에서의 성공적 개최에 이어 서울 도심 속 대표 공원인 서울숲을 배경으로 정원·문화·예술이 어우러진 행사를 선보인다는 계획이다. 10월에는 ‘매헌시민의숲’에서 가을 축제도 동시에 펼쳐진다.</strong></p>
<p class="newsCont">○ 2025년 보라매공원에서 165일간 1,044만 명이 방문하며 서울시 대표 ‘텐밀리언셀러’ 행사로 거듭난 ‘서울국제정원박람회’는 내년에는 ‘천만 명의 도시, 천만 명의 정원, 천만 명의 방문’이라는 의미를 담아 ‘천만의 정원’이라는 새로운 부제를 달고 진행된다.</p>
<p class="newsTitle">□ 서울숲은 한강과 성수, 왕십리 일대를 잇는 서울의 대표적 생태축으로, 도시와 자연, 사람과 예술이 공존하는 공간이다. 시는 이번 정원박람회를 통해 서울숲뿐 아니라 한강·응봉산·중랑천·뚝섬 일대를 연계한 ‘가든 커넥터 네트워크’를 조성해 ‘서울형 정원문화의 중심지’로 재조명할 계획이다.</p>
<p class="newsTitle"><strong>□ 이번 국제공모의 주제는 ‘서울류(流)-The Wave of Seoul’로 개소당 250㎡ 내외 면적의 5개 작품을 모집한다. ‘서울의 흐름’을 의미하는 ‘서울류’는 한류를 넘어 ‘서울다움’에 집중한 주제다. 시는 서울이라는 도시가 만들어내는 문화적 힘과 콘텐츠를 정원으로 해석한, 창의적이고 수준 높은 작품들이 제시되길 기대한다고 밝혔다.</strong></p>
<p class="newsTitle">□ 시는 이번 작가정원 작품은 주변 환경과 어울리는 창의적이고 예술적인 ‘식재’ 위주의 자연주의 정원을 권장하며 과도한 조형적 시설물 설치는 지양한다고 강조했다. 또한 참가자는 작품 조성 이후에도 행사 기간 동안 정원의 유지관리에 참여해야 한다고 밝혔다. 이를 통해 계절 변화에 따라 다양한 아름다움을 보여주고 오랜 기간 지속가능한 정원을 선보인다는 계획이다.</p>
<p class="newsTitle">□ 심사는 1차 서류 심사로 10팀을 선발한 후 2차 PT 심사를 통해 최종 5팀을 선정할 계획이다. 선정된 작품은 2026년 봄 서울숲 내 주요 대상지에 개소당 약 250㎡ 규모로 조성될 예정이다. 조성 후에는 내년 4월 3차 현장심사를 통해 금상·은상·동상을 선정해 2026 정원박람회 개막식 당일 시상할 예정이다.</p>
<p class="newsCont">○ 작가정원은 개소당 7천만원의 지원금을 받아 조성되며, 시상금은 금상(1팀)에 1천만원, 은상(2팀)에 6백만원, 동상(2팀)에 3백만원이 수여된다.</p>
<p class="newsTitle">□ ‘2026 서울국제정원박람회 작가정원 국제공모’ 작품 접수는 25.12월 5일(금)부터 12월 8일(월) 16시(한국시각·GMT+9)까지 진행된다. 공모에 대한 자세한 사항은 서울시 누리집(고시·공고) 및 서울국제정원박람회 누리집(<a href="//festival.seoul.go.kr/garden" rel="noopener" target="_blank">festival.seoul.go.kr/garden</a>) 등에서 확인할 수 있다.</p>
<p class="newsTitle">□ 시는 이번 공모를 통해 서울숲을 중심으로 ‘정원도시 서울’의 문화적 확장을 이어간다. 2024년 뚝섬의 ‘시민대정원’, 2025년 보라매공원의 ‘텐밀리언셀러’에 이어, 2026년 서울숲에서는 도심 속에서 자연과 문화가 교차하는 새로운 ‘정원문화의 물결’을 제시하겠다는 의지다.</p>
<p class="newsTitle"><strong>□ 이수연 서울시 정원도시국장은 “2026 서울국제정원박람회는 서울숲의 풍부한 자연 생태적 맥락 위에 ‘K-컬처 콘텐츠와 결합한 스토리가 있는 예술정원’으로 조성할 예정”이라며 “서울의 정원은 단순히 식물을 심는 공간이 아니라 아름다움에 문화와 스토리를 더한 공간으로, 이를 통해 ‘서울국제정원박람회-천만의 정원’을 명실상부한 글로벌 정원문화 축제로 만들겠다”라고 밝혔다.</strong></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="서울시는 오는 12월 8일(월)까지 ‘2026 서울국제정원박람회(이하 2026 정원박람회)’의 작가정원 5개 작품에 대한 국제공모를 진행하고, ‘서울류(流)-The Wave of Seoul’을 주제로 한류를 넘어 ‘서울다움’을 보여줄 정원 작품을 찾는다." data-img="" data-title="2026 서울국제정원박람회, 서울다움 담은 작가정원 국제 공모" data-url="https://news.seoul.go.kr/env/?p=565246" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565246&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565246")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565246")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565246&amp;title=2026+%EC%84%9C%EC%9A%B8%EA%B5%AD%EC%A0%9C%EC%A0%95%EC%9B%90%EB%B0%95%EB%9E%8C%ED%9A%8C%2C+%EC%84%9C%EC%9A%B8%EB%8B%A4%EC%9B%80+%EB%8B%B4%EC%9D%80+%EC%9E%91%EA%B0%80%EC%A0%95%EC%9B%90+%EA%B5%AD%EC%A0%9C+%EA%B3%B5%EB%AA%A8")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/env/?p=565246"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="565246"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/env/archives/565246"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/env/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/env/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="25"/>
<input name="post_id" type="hidden" value="565246"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-sapgreen" href="https://news.seoul.go.kr/env/archives/category/planting-trees-news_c1/pnanting-trees-news-n1?queryString" title="조경 소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '- ‘2026 서울국제정원박람회’ 대표할 작가정원 5개소 국제공모 …12.5.~12.8. 접수 - 국내외 전문가 대상 정원작품 모집…서울숲 일대 존치정원으로 지속가능성 강조 - 공모주제 ‘서울류(流)-The Wave of Seoul’로 K문화 선도하는 ‘서울다움’을 정원으로 표현 - 2026 박람회는 서울숲 일대에서 26년 5~10월 개최…매헌시민의숲 가을', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/mobile-themes/seoul/images/ico/icon-link-pc.png', '2025-11-10 16:23:33+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574835', '(새소식2025-98)(#인천)''인천검단신도시 AB13블록 호반써밋 3차'' 서울시 장애인 기관추천 특별공급 ...', '43a3c7f720e715e0b72e10df6d6569e8', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><span style="color: #0000ff;"><strong>필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). </strong></span><strong>단, 예비추천자는 재추천 제한기간의 적용을 받지 않음.</strong></p>
<p><strong>※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 <span style="background-color: #ffff99;">무주택으로 인정 요청하는 경우</span></strong><span style="color: #0000ff;">[<a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">(클릭)</a><a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">「주택공급에 관한 규칙」 제53조(주택소유 여부 판정기준) 증빙자료 안내 &lt; 복지 &lt; 서울특별시 (seoul.go.kr)]</a></span><strong> 따라 반드시 증빙자료 제출</strong></p>
<p>※ 세대구성원 전원의 최근 10년간 지방세 세목별 과세증명서<strong>(재산세 주택분)</strong>를 구비하여야 함(용도 : 무주택세대 구성원 기간 확인용)</p>
<p><strong>※ 기관추천 절차</strong></p>
<table>
<tbody>
<tr>
<td colspan="3">
<p><b>인천검단신도시 </b><b>AB13</b><b>블록 호반써밋 </b><b>3</b><b>차</b></p>
</td>
</tr>
<tr>
<td>
<p><b>절차</b></p>
</td>
<td>
<p><b>일정</b></p>
</td>
<td>
<p><b>참고사항</b></p>
</td>
</tr>
<tr>
<td>
<p>1.주소지관할</p>
<p>동주민센터</p>
<p>방문 신청</p>
</td>
<td>
<p><b>11.13.(</b><b>목</b><b>)-11.17.(</b><b>월</b><b>)</b></p>
<p><b>15:00</b>까지</p>
<p>(주민센터 접수기준)</p>
</td>
<td>
<p>신청자격 : 서울시 등록 만 19세 이상 장애인으로 입주자모집공고일 현재 무주택 세대구성원이며, 서울시에 3개월 이상 계속 거주하고 있는 자</p>
</td>
</tr>
<tr>
<td>
<p>2. 입주자모집공고</p>
</td>
<td>
<p><b>11.21.(</b><b>금</b><b>) </b>예정</p>
</td>
<td>
<p>분양 주택 홈페이지 및 청약홈에서 확인 가능</p>
</td>
</tr>
<tr>
<td>
<p>3. 기관추천</p>
<p>포기서약서 제출</p>
</td>
<td>
<p><b>11.24.(</b><b>월</b><b>) 16:00</b>까지</p>
</td>
<td>
<p><u>주민센터 방문 혹은 </u><u>Fax </u><u>제출</u> (Fax : 02-768-8875)</p>
<p>[<b>발송 후 장애인자립지원과</b><b>(02-2133-9611)</b><b>로 유선 연락 필수</b>]</p>
<p>※입주자 모집공고 확인 후 신청의사 없어진 경우 제출</p>
</td>
</tr>
<tr>
<td>
<p>4. 추천자명단공고</p>
</td>
<td>
<p><b>11.26.(</b><b>수</b><b>) 16:00</b></p>
</td>
<td>
<p>추천자 개별통지 및 복지포털 홈페이지 게시</p>
<p>※서울복지포털 홈페이지 : http://wis.seoul.go.kr</p>
</td>
</tr>
<tr>
<td>
<p>5. 인터넷청약접수</p>
</td>
<td>
<p><b>12.1.(</b><b>월</b><b>) </b>예정</p>
</td>
<td>
<p>청약홈 홈페이지를 통한 인터넷 청약(공인인증서 필요)</p>
</td>
</tr>
<tr>
<td>
<p>6. 당첨자 발표일</p>
</td>
<td>
<p><b>12.9.(</b><b>화</b><b>) </b>예정</p>
</td>
<td>
<p>청약홈 홈페이지 통한 발표 (문의: 1644-7445)</p>
</td>
</tr>
</tbody>
</table>
<p><span><strong>•특별공급 기관추천 신청 자격</strong> : 1. 신청인(장애</span><span>인 본인)이 만 19세 이상 성년</span></p>
<p><span>                                      2. 신청인(장애인 본인)이 서울시에 3개월 이상 계속하여 거주하고 있는 자 </span></p>
<p><span>                                      3. 입주자모집공고일 현재 세대구성원 모두 무주택(주택공급에 관한 규칙 제2조4항, 제4조 5항, </span><span>제35조) 위 3가지 조건을 모두 충족한 자</span></p>
<p><strong>•특별공급 기관추천 선정 기준</strong> : 우선순위 배점기준표(첨부파일 붙임1 참고)에 의거하여 고득점자를 선정</p>
<p><strong>•구비서류</strong></p>
<table>
<tbody>
<tr>
<td> </td>
<td>구비서류</td>
</tr>
<tr>
<td style="text-align: left;">전체 신청자 구비서류</td>
<td style="text-align: left;">
<p>1. 첨부파일 붙임1 특별공급신청서류[특별공급 신청서, 장애인 특별공급 우선순위 배점기준표, 개인정보 동의서, 무주택서약서]</p>
<p>2. 주민등록표등본</p>
<p>3. 주민등록표초본</p>
<p>4. 가족관계증명서</p>
<p>5. 세대구성원 전원의 지방세 세목별 과세증명서[‘전국’단위/재산세(주택) 항목/최근10년치로 조회]</p>
<p>  ※주민센터에서 발급 가능, 위임하여 발급할 경우 <span style="font-size: 12px;">''위임장'' 및 ''위임한 자의 신분증과 도장'' 지참</span></p>
</td>
</tr>
<tr>
<td>해당자 구비서류</td>
<td>
<p style="text-align: left;">1. 첨부파일 붙임1 특별공급신청서류 中 위임장(배우자, 직계존비속에게 위임할 경우 필수 제출)</p>
<p style="text-align: left;">2. 등기사항증명서</p>
<p style="text-align: left;">    [<strong>지방세(주택분 재산세 항목) 납부자의 경우 필수 제출</strong>. 주택을 여러 번 매각한 경우 마지막에 매각한 주택에 대해서만 제출.]</p>
<p>    [주민센터 무인민원 발급기 통해 발급 가능한지 해당 주민센터 확인, 대법원인터넷등기소(http://www.iros.go.kr) 통한 온라인 발급 가능]</p>
</td>
</tr>
<tr>
<td style="text-align: left;"><strong>신청 포기자 구비서류</strong></td>
<td>
<p style="text-align: left;">1.<span> <strong>기관추천 포기 서약서 [<b>11.24.(</b><b>월</b><b>) 16:00</b>까지 </strong></span><span><strong>주민센터 제출 또는 Fax제출]</strong><br/></span><span>* <strong>팩스번호 : 02-768-8875 </strong> 발송 시 <strong>장애인자립지원과 유선 연락 필수(02-2133-7462)</strong></span></p>
</td>
</tr>
</tbody>
</table>
<p> </p>
<p><b><strong>※</strong> </b><b>특별공급 개요</b></p>
<p>- 특별공급 대상 : 인천검단신도시 AB13블록 호반써밋 3차(인천광역시 서구 원당동 1063-2일원)</p>
<p>- 특별공급 세대 : 4세대 (서울시 고득점자 추천, 장애인 특별공급 배점 확인)</p>
<table>
<tbody>
<tr>
<td colspan="2">
<p><b>타입</b></p>
</td>
<td>
<p><b>84A</b></p>
</td>
<td>
<p><b>84B</b></p>
</td>
<td>
<p><b>84C</b></p>
</td>
<td>
<p><b>84D</b></p>
</td>
<td>
<p><b>합계</b></p>
</td>
</tr>
<tr>
<td rowspan="2">
<p><b>추천</b></p>
</td>
<td>
<p><b>확정</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>4</b></p>
</td>
</tr>
<tr>
<td>
<p><b>예비</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>20</b></p>
</td>
</tr>
</tbody>
</table>
<p>- 분양문의 :<strong><span style="background-color: #ffff00; color: #0000ff;"> 1670-1331</span></strong></p>
<p> </p>
<p class="HStyle0"><strong><span style="line-height: 160%; letter-spacing: -0.05em; font-family: ''맑은 고딕''; font-size: 12pt; position: relative;">• 관련 문의 </span></strong></p>
<p><strong><span>   ※ 분양문의:<span style="background-color: #ffff00; color: #0000ff;"> 1670-1331</span></span></strong><strong style="font-size: 12px;">(분양가격, 공급 일정, 계약금 등의 납부시기, 입주자에 대한 융자지원 내용 등 모든 주택 관련 문의)</strong></p>
<p><strong><span>   ※ 청약 관련 문의 : 청약홈 콜센터(1644-7445) (기관추천 이후 청약 절차에 관한 모든 문의)</span></strong><span></span></p>
<p><span><strong>   ※ 기관추천 관련 문의 : 다산콜센터(02-120), </strong></span><span><strong>서울시청 상담지원관(02-2133-7462)</strong></span></p>
<p> </p>
<div>
<p><span><strong><em>※신청 시 유의사항 안내</em></strong></span></p>
<p><span>○ 7월부터 시행되는 ''장애인 특별공급 위임장 작성 가능 조건 및 무주택 기간 산정 변경 안내''를 확인부탁드립니다.</span></p>
<p><span>○ 장애인 특별공급 주의사항</span></p>
<p>당첨자 발표 이후라도 주택소유 여부, 수도권 거주요건, 재당첨 제한 등의 신청자격에대하여 확인한 결과 부적격자(공급대상에서 제외되는 자)로 판명되거나 당첨자 서류 제출일에 당첨자 서류를 제출하지 아니할 경우에는 불이익(계약체결 불가, 일정기간 입주자저축 사용 및 입주자선정 제한 등)을 받으니 반드시 입주자모집공고문의 신청 자격, 기준, 일정, 방법, 유의사항 등을 정확히 확인 후 신청하시기 바랍니다.(상세사항 붙임 안내문 참고 혹은<strong><span style="background-color: #ffff00; color: #0000ff;"> 1670-1331</span></strong><span style="font-size: 12px;">전화 문의)</span></p>
<p><span>○ 최근 속칭 브로커(분양권 불법 명의대여 알선)에게 속아 일정 금액을 받고 분양권 명의를 대여해주는 사례가 있습니다.</span></p>
<p><span>     브로커는 물론 명의를 대여해주신 분들께서도 「주택법」 위반으로 처벌받을 수 있으니 주의하시기 바랍니다.</span></p>
<p><span>     불법 명의대여로 추천받은 사례가 발견되는 경우, 수사기관에 고발대상이 되며, 기관추천 기회가 박탈됨을 알려드립니다.</span></p>
<p><span>     불법 명의대여 신고 : <strong>서울시 장애인자립지원과 또는 서울시 민생사법경찰단(02-2133-8883)</strong></span></p>
</div>
<div>
<p><span>○ 기초수급, 차상위계층, 장애인연금 대상자는 분양권 계약 시, 정부 보조금이 중지될 수 있으니 이 점 고려하시어 신청해주시기 </span><span>바랍니다.</span></p>
<p>○ <strong><span style="background-color: #ffffff;">예비자 추첨방식 :</span></strong>기관추천 특별공급 당첨 대상자(확정자)가 청약 신청일에 신청을 하지 않은 경우와 특정유형의 특별공급에서 미달이 발생한 경우에 해당 물량은 <span style="text-decoration: underline;">기관추천 예비자와 전체 특별공급 신청자 중 낙첨자를 대상</span>으로 추첨의 방법으로 선정하게 됩니다.(관련 상세문의:<strong><span style="background-color: #ffff00; color: #0000ff;">1644-7445</span></strong>)</p>
<p><span>○ 임대주택 거주자는 분양권 계약 시 「주택공급에 관한 규칙」 개정(분양권은 주택소유자로 간주)으로 임대주택 거주자격이 박탈될 수 </span><span>있습니다.</span></p>
<p>○ 장애인 특별공급 기관추천은 ⌈주택공급에 관한 규칙⌋ 및 주관부처 유권해석에 따라 자격 요건을 판단합니다. 따라서 이에 해당하지 않는 것으로 판별될 경우 신청이 반려되거나 직권으로 정정될 수 있으니 이점 유의하시기 바랍니다.(주택공급에관한규칙 관련 문의:1599-0001)</p>
<p><span>○ 서울시 장애인 특별공급은 &lt;서울복지포털&gt; 홈페이지 공지를 통해 정확한 일정이 공고됩니다. </span></p>
<p><span>     <strong>특별공급 문자알리미 서비스는 통신상의 오류 등으로 발송되지 않더라도 법적인 효력이 없으니, </strong></span><strong>홈페이지를 통해 공지를 수시로 확인하여 주시기 바랍니다.</strong></p>
<p>붙임1.  <a href="//news.seoul.go.kr/welfare/files/2025/07/688821c986dcb0.64140675.zip" rel="noopener" target="_blank">특별공급 신청서류 및 배점기준표(2025)</a></p></div>
<p>붙임2. <a href="//news.seoul.go.kr/welfare/files/2025/11/6912825e98dfc4.66485323.pdf" rel="noopener" target="_blank"> 호반써밋 인천검단Ⅲ_기관추천 특별공급 안내문</a><a href="//news.seoul.go.kr/welfare/files/2025/08/68947eceb2d229.32831662.pdf" rel="noopener" target="_blank"></a></p>
<p>붙임3.  <a href="//news.seoul.go.kr/welfare/files/2025/06/6861e1bf6df0f6.13148985.hwpx" rel="noopener" target="_blank">구비서류 검토 및 우선순위 배점기준표 작성 유의사항</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="(새소식2025-98)(#인천)''인천검단신도시 AB13블록 호반써밋 3차'' 서울시 장애인 기관추천 특별공급" data-img="" data-title="(새소식2025-98)(#인천)''인천검단신도시 AB13블록 호반써밋 3차'' 서울시 장애인 기관추천 특별공급 안내" data-url="https://news.seoul.go.kr/welfare/?p=574835" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574835&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574835")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574835")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574835&amp;title=%28%EC%83%88%EC%86%8C%EC%8B%9D2025-98%29%28%23%EC%9D%B8%EC%B2%9C%29%27%EC%9D%B8%EC%B2%9C%EA%B2%80%EB%8B%A8%EC%8B%A0%EB%8F%84%EC%8B%9C+AB13%EB%B8%94%EB%A1%9D+%ED%98%B8%EB%B0%98%EC%8D%A8%EB%B0%8B+3%EC%B0%A8%27+%EC%84%9C%EC%9A%B8%EC%8B%9C+%EC%9E%A5%EC%95%A0%EC%9D%B8+%EA%B8%B0%EA%B4%80%EC%B6%94%EC%B2%9C+%ED%8A%B9%EB%B3%84%EA%B3%B5%EA%B8%89+%EC%95%88%EB%82%B4")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574835"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574835"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574835"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574835"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/handicap-news_c1/news_handicap-news-n1?queryString" title="장애인복지소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). 단, 예비추천자는 재추천 제한기간의 적용을 받지 않음. ※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 무', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:26:22+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/env/archives/565249', '소화기에도 유효기간이 있다? 폐소화기 버리는 방법', '0b95916c2defc4287a5b3585eafd1c61', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><img alt="251107_기후환경본부_에코의 모든 것_폐소화기 처리 방법_시안_v1_01" class="alignnone size-large wp-image-565254" decoding="async" fetchpriority="high" height="1024" sizes="(max-width: 819px) 100vw, 819px" src="//news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-819x1024.png" srcset="https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-819x1024.png 819w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-240x300.png 240w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-160x200.png 160w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-768x960.png 768w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-1229x1536.png 1229w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-1638x2048.png 1638w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-62x78.png 62w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-172x215.png 172w" style="font-style: inherit; font-weight: inherit;" width="819"/></p>
<p> </p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-09b2cd70-dfa5-4e81-9510-37e292f189cd"><span class="se-fs- se-ff-nanumsquare" id="SE-0091bf85-1e4a-4bf9-b617-e5a103180129"><b>11월 9일은 소방의 날!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-de4a2919-41cf-4e15-9141-026371c14ef5"><span class="se-fs-fs19 se-ff-nanumsquare" id="SE-8abcfdc7-209f-4212-acbe-2110232a7b78"><b>소화기에도 유효기간이 있다고?</b></span></p>
<p> </p>
<p><img alt="251107_기후환경본부_에코의 모든 것_폐소화기 처리 방법_시안_v1_02" class="alignnone size-large wp-image-565255" decoding="async" height="1024" sizes="(max-width: 819px) 100vw, 819px" src="//news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-819x1024.png" srcset="https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-819x1024.png 819w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-240x300.png 240w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-160x200.png 160w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-768x960.png 768w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-1229x1536.png 1229w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-1638x2048.png 1638w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-62x78.png 62w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-172x215.png 172w" style="font-family: inherit; font-style: inherit; font-weight: inherit;" width="819"/></p>
<p> </p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-3c1642e5-218b-42b4-8fb8-44782523efdb"><span class="se-fs- se-ff-nanumsquare" id="SE-a3563f46-c9e8-40e9-a6e2-25f1b6951a27">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-a5ac91d7-6344-4a4a-886c-cf846a3097ba"><span class="se-fs-fs19 se-ff-nanumsquare" id="SE-87c43ae6-4e84-4375-93dd-f9dde60dbf04"><b>소화기의 유효기간은 10년?</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-70bf3674-5086-459c-abec-20db793e9c68"><span class="se-fs- se-ff-nanumsquare" id="SE-41ef8760-b594-4ad1-ad3f-a8d9f4da32de">소화기의 유효기간은 제조 연월로부터 10년으로,</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-11231b97-987e-4894-883a-aae074abfddb"><span class="se-fs- se-ff-nanumsquare" id="SE-286de066-4c1a-431e-ae48-ba1f1c105fe3"><b>''소방시설 설치 및 관리에 관한 법률''</b></span><span class="se-fs- se-ff-nanumsquare" id="SE-12fe4880-2d8a-4e9b-89fd-5b37d7268273">에 따라 </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-2879003f-02d1-4a6d-87d3-ead6090d67ae"><span class="se-fs-fs16 se-ff-nanumsquare" id="SE-eb8b9ed5-fcc2-4e1a-826e-9a55999292d5"><b>10년이 지난 분말 소화기는 폐기해야 해요. </b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-cc1fd3e0-fadc-4cae-bdc5-f199686876bf"><span class="se-fs- se-ff-nanumsquare" id="SE-90584b31-caf7-435c-b718-c5128d4754e6">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-443fa924-88ed-4691-97f0-5160e6885e59"><span class="se-fs- se-ff-nanumsquare" id="SE-960a003c-edae-455e-a842-3b4cb897f433">단, 한국소방산업기술원으로부터 성능 확인을 받은 경우 </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-16da4944-5a65-42c0-8e95-4c3cec667cab"><span class="se-fs- se-ff-nanumsquare" id="SE-dca57dd0-5e81-4c33-b0b4-17628dfaa537"><b>1회에 한하여 3년을 연장하여 사용</b></span><span class="se-fs- se-ff-nanumsquare" id="SE-57b2cfe2-d835-415b-9d12-5bada009b4c1">할 수 있어요. </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-759f33a3-7e42-4b5f-b236-47fb1cc64d86"><span class="se-fs- se-ff-nanumsquare" id="SE-8df7639f-9076-4841-93f1-afb53bfc2947">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-fc4ab388-971d-4fe5-bc2b-95a9cf2e9f3a"><span class="se-fs- se-ff-nanumsquare" id="SE-6ea971a4-5322-4c5a-a2d6-72fc17cdb1e1"><b>유효기간이 지나지 않았더라도 </b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-d2ab0bd4-5e83-406b-8ec1-19738cdb4ebb"><span class="se-fs- se-ff-nanumsquare" id="SE-d1861074-6e12-4247-8679-661e5d308451"><b>1️⃣호스, 안전핀 등 외관의 부식이 심하거나 </b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-aaf1cee2-b92c-437d-b320-a82da6abdd5c"><span class="se-fs- se-ff-nanumsquare" id="SE-3832f9dc-31a0-4c76-b8dd-05e12814ea9f"><b>2️⃣압력계 바늘이 ''빨간색, 노란색'' 영역에 있으면 </b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-bc21efc2-1c74-414e-94ef-95a8ae19a0c5"><span class="se-fs- se-ff-nanumsquare" id="SE-04090695-3b3d-40c6-a7fc-f540b00432be">폐기해야 해요!</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-71f2f95b-da04-4f8c-b92e-9c54f00d56ad"><span class="se-fs- se-ff-nanumsquare" id="SE-2f084848-677d-4f25-877d-065ba516e8de">​</span></p>
<p> </p>
<p><img alt="251107_기후환경본부_에코의 모든 것_폐소화기 처리 방법_시안_v1_03" class="alignnone size-large wp-image-565251" decoding="async" height="1024" sizes="(max-width: 819px) 100vw, 819px" src="//news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-819x1024.png" srcset="https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-819x1024.png 819w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-240x300.png 240w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-160x200.png 160w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-768x960.png 768w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-1229x1536.png 1229w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-1638x2048.png 1638w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-62x78.png 62w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-172x215.png 172w" style="font-family: inherit; font-style: inherit; font-weight: inherit;" width="819"/></p>
<p> </p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-e747bc35-f34e-48ed-9934-367f34c26ca9"><span class="se-fs-fs19 se-ff-nanumsquare" id="SE-02158fe2-447d-4fa8-95d9-6c29b896d45e"><b>소화기는 어떻게 버려야 할까?</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-881e41ce-2332-4c35-aea1-5c95ca2ad995"><span class="se-fs- se-ff-nanumsquare" id="SE-51cf87cf-0547-436f-a7b3-05fb6b7b4f63">유효기간이 지나거나 노후된 소화기는 </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-24a66af9-3f9b-4824-aa23-f751daf6caf8"><span class="se-fs- se-ff-nanumsquare" id="SE-bc72474e-5735-4cda-8e8f-4c1f9b86f6d3"><b>대형폐기물처럼 신고 필증을 부착해 배출</b></span><span class="se-fs- se-ff-nanumsquare" id="SE-227dbde2-bcc8-4cbe-9ff0-a5c2691e256b">해요. </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-47818294-090c-40b5-b5c4-4b26e199b4d4"><span class="se-fs- se-ff-nanumsquare" id="SE-b819eb8e-ef76-4bd0-887f-ede79731d215">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-985dac79-6ebd-40a5-b006-6443acf7062f"><span class="se-fs-fs16 se-ff-nanumsquare" id="SE-67caef45-0615-4e89-a5d4-880bea1c1dcb"><b>✔️오프라인에서는?</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-cd95ca9b-b995-4f0c-a475-9bfee96d4a96"><span class="se-fs- se-ff-nanumsquare" id="SE-648ebf73-7811-472a-8093-245a94656912">가까운 동 주민센터를 방문하여 소화기 폐기물 필증을 발급해요. </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-2603731a-efae-4183-a038-64de32d2c522"><span class="se-fs- se-ff-nanumsquare" id="SE-8da87000-d93f-4527-af38-dabe51a34aaa">폐소화기에 필증을 부착한 후 폐기물 배출장소에 직접 배출해요.</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-1e130f12-3595-4fb7-bb0d-60ce069570f7"><span class="se-fs- se-ff-nanumsquare" id="SE-3385e6f6-3fde-43f2-8eec-8cf79727b310">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-88531063-f416-4fe3-91ed-9621e6768367"><span class="se-fs-fs16 se-ff-nanumsquare" id="SE-3b73407d-8a09-4365-9efd-3d9ab4f3f62b"><b>✔️온라인에서는?</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-12a0dd04-190e-4697-8d5d-4b8bc11f5dcd"><span class="se-fs- se-ff-nanumsquare" id="SE-10fe368d-4c05-4323-a4bc-65316ec110dc">거주하는 자지추 홈페이지에 접속해 </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-fb5590e7-928d-4fc7-8117-4f85ae784d22"><span class="se-fs- se-ff-nanumsquare" id="SE-f628895f-8ed9-40d3-b373-50d9a6025dae">대형폐기물 신청 후 신고필증을 출력하거나 직접 메모해요.</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-e6886496-a8b6-458d-8a63-75de49a54ec5"><span class="se-fs- se-ff-nanumsquare" id="SE-c1ebb343-7805-4a84-919f-751b897b4127">폐소화기에 필증을 부착한 후 수거 신청한 장소에 직접 배출해요. </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-0e82328e-87b2-4276-a7fb-e20ee5f58797"><span class="se-fs- se-ff-nanumsquare" id="SE-dc24a9cc-c619-4434-b2af-4b20e7c40083">​</span></p>
<p> </p>
<p><span style="font-size: 12px;"></span><img alt="251107_기후환경본부_에코의 모든 것_폐소화기 처리 방법_시안_v1_04" class="alignnone size-large wp-image-565252" decoding="async" height="1024" loading="lazy" sizes="(max-width: 819px) 100vw, 819px" src="//news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-819x1024.png" srcset="https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-819x1024.png 819w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-240x300.png 240w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-160x200.png 160w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-768x960.png 768w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-1229x1536.png 1229w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-1638x2048.png 1638w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-62x78.png 62w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-172x215.png 172w" style="font-family: inherit; font-style: inherit; font-weight: inherit;" width="819"/></p>
<p> </p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-ed0889b4-ecff-4051-a369-5f4e1fae0b53"><span class="se-fs-fs19 se-ff-nanumsquare" id="SE-910cd88c-e0ad-44cd-9709-8114fac2f354"><b>🧯11월 9일은 소방의 날🧯</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-d10ed05a-e9ab-49ab-af5c-42acab9b4f19"><span class="se-fs- se-ff-nanumsquare" id="SE-2699151a-186f-4fa4-abd1-85cfa9863210">소방의 날을 맞아 올바른 소화기 사용법을 다시 한번 살펴볼까요? </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-8b85e149-9abd-43a7-ace2-1781d5bc540d"><span class="se-fs- se-ff-nanumsquare" id="SE-eaf6cfb7-5a43-4276-ace3-93e2affef973">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-e8b64724-7478-4efe-8fbf-42703e9f1460"><span class="se-fs-fs16 se-ff-nanumsquare" id="SE-2c398f81-a3da-47f2-993a-a20ea9fc41e3"><b>✨올바른 소화기 사용법✨</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-980697b8-ebdd-49cb-978b-0cb6d76e4a40"><span class="se-fs- se-ff-nanumsquare" id="SE-bae2d0c6-eaa4-41f0-81d4-74ba48848626"><b>1️⃣안전핀을 뽑는다!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-7e068bb9-e092-4a67-b638-605580cc5f51"><span class="se-fs- se-ff-nanumsquare" id="SE-72e59712-bcbd-4467-a66a-a66ecaecb288"><b>2️⃣호스를 불쪽으로 향한다!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-6990f835-0e03-4b77-8404-bb5fb3163d6d"><span class="se-fs- se-ff-nanumsquare" id="SE-d5ec1bbf-96eb-463d-a3ae-cffb95d6b2cb"><b>3️⃣손잡이를 움켜 잡아 불을 끈다!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-05f425f0-da66-4eef-a337-fd3a72140815"><span class="se-fs- se-ff-nanumsquare" id="SE-4633faa3-cca7-41ab-871a-15b3cfe50c02">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-02f4d306-3b7a-4a00-b053-323b6a9cf977"><span class="se-fs- se-ff-nanumsquare" id="SE-5e80c63e-1919-45f0-8d78-bcd2d8f94cd3">소화기 1대는 소방차 1대와 같은 역할을 할 정도로 </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-8ab153bd-179a-4822-bd27-dac014257859"><span class="se-fs- se-ff-nanumsquare" id="SE-0337cd7d-7534-4fec-895e-59e5e795db78">초기 화재 대응에 중요한 도구예요!</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-78ab2267-5864-49b5-9981-b82be947926f"><span class="se-fs- se-ff-nanumsquare" id="SE-4631a7da-824f-45fe-ad40-00e3904f3cbe"><b>화재 발생 시 신속하게 대응할 수 있도록 미리미리 체크하세요!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-fe40a936-dcb5-4965-97e3-e1826da2686f"><span class="se-fs- se-ff-nanumsquare" id="SE-937d8b0c-dc25-4dec-879c-0fef928d722e">​</span></p>
<p> </p>
<p><span style="font-size: 12px;"></span><img alt="251107_기후환경본부_에코의 모든 것_폐소화기 처리 방법_시안_v1_05" class="alignnone size-large wp-image-565253" decoding="async" height="1024" loading="lazy" sizes="(max-width: 819px) 100vw, 819px" src="//news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-819x1024.png" srcset="https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-819x1024.png 819w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-240x300.png 240w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-160x200.png 160w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-768x960.png 768w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-1229x1536.png 1229w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-1638x2048.png 1638w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-62x78.png 62w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-172x215.png 172w" style="font-family: inherit; font-style: inherit; font-weight: inherit;" width="819"/><span style="font-size: 12px;"> </span><span style="font-size: 12px;"> </span></p>
<p> </p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-02eb53e6-223e-41e5-b29a-3ae39dcd6dc6"><span class="se-fs-fs16 se-ff-nanumsquare" id="SE-1af0ae78-51e9-48b7-9ae5-76a41cb5ec78"><b>11월 9일은 소방의 날!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-ce863341-f5c2-4b88-b406-87e4f053ab57"><span class="se-fs- se-ff-nanumsquare" id="SE-f669f71f-c496-4990-b3d2-3d861317a68f"><b>여러분의 안전을 위한 소화기, </b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-27cfb797-8206-4f76-8a97-29c7a87bff11"><span class="se-fs- se-ff-nanumsquare" id="SE-bfd16541-15f8-4e85-aea9-83a5d3a610d4"><b>지금 바로 점검해 보세요!</b></span></p>
<p> </p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="소화기의 유효기간은 제조 연월로부터 10년으로, 유효기간이 지난 분말 소화기는 폐기해야 해요. 유효기간이 지나지 않았더라도 1️⃣호스, 안전핀 등 외관의 부식이 심하거나 2️⃣압력계 바늘이 ''빨간색, 노란색'' 영역에 있으면 폐기해야 한답니다.
어떻게 버려야 하는지 카드뉴스를 통해 확인해 보세요!" data-img="https://news.seoul.go.kr/env/files/2025/11/20251110_163049.png" data-title="소화기에도 유효기간이 있다? 폐소화기 버리는 방법" data-url="https://news.seoul.go.kr/env/?p=565249" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565249&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565249")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565249")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565249&amp;title=%EC%86%8C%ED%99%94%EA%B8%B0%EC%97%90%EB%8F%84+%EC%9C%A0%ED%9A%A8%EA%B8%B0%EA%B0%84%EC%9D%B4+%EC%9E%88%EB%8B%A4%3F+%ED%8F%90%EC%86%8C%ED%99%94%EA%B8%B0+%EB%B2%84%EB%A6%AC%EB%8A%94+%EB%B0%A9%EB%B2%95")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/env/?p=565249"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="565249"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/env/archives/565249"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/env/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/env/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="25"/>
<input name="post_id" type="hidden" value="565249"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-sapgreen" href="https://news.seoul.go.kr/env/archives/category/climate-environment-news_c1/climate-environment-news-n1?queryString" title="기후환경 소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '11월 9일은 소방의 날! 소화기에도 유효기간이 있다고? ​ 소화기의 유효기간은 10년? 소화기의 유효기간은 제조 연월로부터 10년으로, ''소방시설 설치 및 관리에 관한 법률'' 에 따라 10년이 지난 분말 소화기는 폐기해야 해요. ​ 단, 한국소방산업기술원으로부터 성능 확인을 받은 경우 1회에 한하여 3년을 연장하여 사용 할 수 있어요. ​ 유효기간이 지나', '1100000000', 'https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-819x1024.png', '2025-11-10 16:31:25+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574853', '호흡기감염병 예방을 위한 5대 예방수칙!(엘리베이터용)', 'b4d986c3d219a780df665a164bd1c0a7', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p></p>
<div style="background: #f1f1f1; padding: 10px; border: 1px dotted #dddddd; width: 98%; height: 200px; margin-bottom: 3px; overflow-y: auto;"><strong>[영상자막]</strong><br/>호흡기감염병 예방을 위한 5대 예방수칙!
<p>1. 기침예절! 휴지나 옷소매로 입과 코 가리고 증상이 있을 땐 마스크 착용<br/>2. 30초 이상, 흐르는 물에 비누로 손 씻기<br/>3. 손으로 눈, 코, 입 만지지 않기<br/>4. 실내 환기는 하루 3번 ~ 매회 10분 이상!<br/>5. 발열 및 호흡기 증상 시 의료기관 방문, 진료받기</p>
<p>호흡기 감염병 예방수칙, 모두의 건강을 위해 꼭 지킵시다!</p></div>
<p> </p>
<p><a href="//news.seoul.go.kr/welfare/files/2025/11/691285b084c120.38822818.zip" rel="noopener" target="_blank">☞호흡기감염병 예방수칙(엘리베이터용) 다운받기</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="호흡기감염병 예방을 위한 5대 예방수칙!
1. 기침예절, 마스크 착용 2. 손씻기 3. 손으로 눈,코,입 만지지 않기 4. 실내환기 하루 3번 5. 증상 시 의료기관 방문, 진료받기
호흡기 감염병 예방수칙, 모두의 건강을 위해 꼭 지킵시다!" data-img="" data-title="호흡기감염병 예방을 위한 5대 예방수칙!(엘리베이터용)" data-url="https://news.seoul.go.kr/welfare/?p=574853" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574853&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574853")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574853")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574853&amp;title=%ED%98%B8%ED%9D%A1%EA%B8%B0%EA%B0%90%EC%97%BC%EB%B3%91+%EC%98%88%EB%B0%A9%EC%9D%84+%EC%9C%84%ED%95%9C+5%EB%8C%80+%EC%98%88%EB%B0%A9%EC%88%98%EC%B9%99%21%28%EC%97%98%EB%A6%AC%EB%B2%A0%EC%9D%B4%ED%84%B0%EC%9A%A9%29")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574853"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574853"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574853"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574853"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/infection-quarantine-c1/infection-data-c1/infection-video-n1?queryString" title="영상자료">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '[영상자막] 호흡기감염병 예방을 위한 5대 예방수칙! 1. 기침예절! 휴지나 옷소매로 입과 코 가리고 증상이 있을 땐 마스크 착용 2. 30초 이상, 흐르는 물에 비누로 손 씻기 3. 손으로 눈, 코, 입 만지지 않기 4. 실내 환기는 하루 3번 ~ 매회 10분 이상! 5. 발열 및 호흡기 증상 시 의료기관 방문, 진료받기 호흡기 감염병 예방수칙, 모두의 ', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:41:15+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574844', '진드기매개감염병 예방을 위한 야외 활동 시 예방수칙(엘리베이터용)', '615045c9ddef96c750f3e8cdf32e99ff', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p></p>
<div style="background: #f1f1f1; padding: 10px; border: 1px dotted #dddddd; width: 98%; height: 200px; margin-bottom: 3px; overflow-y: auto;"><strong>[영상자막]</strong><br/>진드기매개감염병 야외 활동 시 예방수칙
<p>세균에 감염된 진드기에 물리면 중증열성혈소판감소증후군(SFTS), 라임병, 쯔쯔가무시증에 감염될 수 있어요</p>
<p>야외활동 시 긴 옷 착용, 피부 노출 최소화!<br/>진드기 기피제 사용하기!<br/>풀밭에 그냥 앉지 않기!<br/>야외 활동 후 옷 세탁은 필수!<br/>샤워 시 몸에 벌레 물린 상처 확인!<br/>감염 증상 시 의료기관 방문!</p>
<p>예방수칙만 잘 지키면, ''진드기'' 걱정 없어요!</p>
<p>문의 120 다산콜</p></div>
<p> </p>
<p><a href="//news.seoul.go.kr/welfare/files/2025/11/691283ee808aa3.84375970.zip" rel="noopener" target="_blank">☞진드기매개감염병 예방수칙 동영상(엘리베이터용) 다운받기</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="세균에 감염된 진드기에 물리면 중증열성혈소판감소증후군(SFTS), 라임병, 쯔쯔가무시증에 감염될 수 있어요
예방수칙만 잘 지키면, ''진드기'' 걱정 없어요!" data-img="" data-title="진드기매개감염병 예방을 위한 야외 활동 시 예방수칙(엘리베이터용)" data-url="https://news.seoul.go.kr/welfare/?p=574844" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574844&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574844")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574844")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574844&amp;title=%EC%A7%84%EB%93%9C%EA%B8%B0%EB%A7%A4%EA%B0%9C%EA%B0%90%EC%97%BC%EB%B3%91+%EC%98%88%EB%B0%A9%EC%9D%84+%EC%9C%84%ED%95%9C+%EC%95%BC%EC%99%B8+%ED%99%9C%EB%8F%99+%EC%8B%9C+%EC%98%88%EB%B0%A9%EC%88%98%EC%B9%99%28%EC%97%98%EB%A6%AC%EB%B2%A0%EC%9D%B4%ED%84%B0%EC%9A%A9%29")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574844"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574844"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574844"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574844"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/infection-quarantine-c1/infection-data-c1/infection-video-n1?queryString" title="영상자료">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '[영상자막] 진드기매개감염병 야외 활동 시 예방수칙 세균에 감염된 진드기에 물리면 중증열성혈소판감소증후군(SFTS), 라임병, 쯔쯔가무시증에 감염될 수 있어요 야외활동 시 긴 옷 착용, 피부 노출 최소화! 진드기 기피제 사용하기! 풀밭에 그냥 앉지 않기! 야외 활동 후 옷 세탁은 필수! 샤워 시 몸에 벌레 물린 상처 확인! 감염 증상 시 의료기관 방문! 예', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:32:12+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574870', '(일정변경)(#의왕)''의왕시청역 SK VIEW 아이파크'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안...', 'f2ee88becfc873943d2b734b55da47f5', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><span style="color: #0000ff;"><strong>시행사의 요청으로 ''의왕시청역 SK VIEW 아이파크'' 장애인 특별공급 일정이 변경되었습니다.</strong></span></p>
<p><span style="color: #ff0000;"><strong>   ※ 신청<span style="color: #ff0000;">일자</span></strong><span style="text-decoration: underline;"><b>[</b></span><u><b>11.6.(</b></u><u><b>목</b></u><u><b>)-11.10.(</b></u><u><b>월</b></u><u><b>) </b></u><u><b>1</b></u><u><b>5:00</b></u><u>까지</u><span style="text-decoration: underline;"><b></b></span><span style="text-decoration: underline;"><strong>(</strong><b>주민센터</b><b> 접</b></span><u><b>수기준</b></u><u><b>)</b></u><b></b><strong><b>]</b></strong><strong>에는 변동이 없으니 착오 없으시길 바랍니다.</strong></span></p>
<p> </p>
<table>
<tbody>
<tr>
<td>
<p><strong><span style="color: #000000;"><span>''의왕시청역 SK VIEW 아이파크</span></span></strong><strong><span style="color: #000000;"><span>''</span><span> 장애인 특별공급 일정 변경 안내</span></span></strong></p>
</td>
</tr>
</tbody>
</table>
<p>&lt; 다      음 &gt;</p>
<table>
<tbody>
<tr>
<td colspan="3">
<p><b>의왕시청역 </b><b>SK VIEW </b><b>아이파크</b></p>
</td>
</tr>
<tr>
<td>
<p>절차</p>
</td>
<td>
<p>기존</p>
</td>
<td>
<p><b>1</b><b>차 변경</b></p>
</td>
</tr>
<tr>
<td>
<p>1. 주소지 관할</p>
<p>동주민센터 방문 신청</p>
</td>
<td colspan="2">
<p>변동사항 없음</p>
<p><u><b>[</b></u><u><b>11.6.(</b></u><u><b>목</b></u><u><b>)-11.10.(</b></u><u><b>월</b></u><u><b>) </b></u><u><b>1</b></u><u><b>5:00</b></u><u>까지</u><u>(</u><u>주민센터 접수기준</u><u>)</u><u><b>]</b></u></p>
</td>
</tr>
<tr>
<td>
<p>2. 입주자모집공고</p>
</td>
<td>
<p>11.14.(금)예정</p>
</td>
<td>
<p><u><b>11.21.(</b></u><u><b>금</b></u><u><b>)</b></u><u>예정</u></p>
</td>
</tr>
<tr>
<td>
<p>3. 기관추천</p>
<p>포기서약서 제출</p>
</td>
<td>
<p>11.17.(월) 16:00까지</p>
</td>
<td>
<p><u><b>11.24.(</b></u><u><b>월</b></u><u><b>) 16:00</b></u><u>까지</u></p>
</td>
</tr>
<tr>
<td>
<p>4.입주자모집공고변경에 따른 배점조정신청서 제출</p>
</td>
<td>
<p>-</p>
</td>
<td>
<p><u><b>11.24.(</b></u><u><b>월</b></u><u><b>) 16:00</b></u><u>까지</u></p>
</td>
</tr>
<tr>
<td>
<p>5. 추천자명단공고</p>
</td>
<td>
<p>11.19.(수) 16:00</p>
</td>
<td>
<p><u><b>11.26.(</b></u><u><b>수</b></u><u><b>) 16:00</b></u></p>
</td>
</tr>
<tr>
<td>
<p>6. 인터넷청약접수</p>
</td>
<td>
<p>11.24.(월) 예정</p>
</td>
<td>
<p><u><b>12.1.(</b></u><u><b>월</b></u><u><b>)</b></u> <u>예정</u></p>
</td>
</tr>
<tr>
<td>
<p>7. 당첨자 확인</p>
</td>
<td>
<p>12.3.(수) 예정</p>
</td>
<td>
<p><u><b>12.10.(</b></u><u><b>수</b></u><u><b>)</b></u> <u>예정</u></p>
</td>
</tr>
</tbody>
</table>
<div>
<p><span style="color: #ff0000;"><strong>   ※ 신청일자에는 변동이 없으니 착오 없으시길 바</strong></span><span style="color: #ff0000;"><strong>랍니다.</strong></span></p>
</div>
<p><strong><span>   ※ 분양문의 :</span></strong> <strong>031-427-1912(분양가격, 공<span>급 일정, 계약금 등의 납부시기, 입주자에 대한 융자지원 내용 등 모든 주택 관련 문의)</span></strong></p>
<p><strong><span>   ※ 청약 관련 문의 : 청약홈 콜센터(1644-7445) (기관추천 이후 청약 절차에 관한 모든 문의)</span></strong><span></span></p>
<p><span><strong>   ※ 기관추천 관련 문의 : 다산콜센터(02-120), </strong></span><span><strong>서울시청 상담지원관(02-2133-7462)</strong></span></p>
<p><strong><span>○ 상기 일정은 시행사의 사업 인허가 진행에 따라 변동 가능하며, 기타 자세한 사항은 시행사 콜센터(031-427-1912)</span></strong><strong style="font-size: 12px;">를 통해 확인하시기 바랍니다.</strong></p>
<p><strong><span>○</span> 특별공급 문자 알리미 서비스와 확정자(또는 예비자)에게 송부되는 문자는 통신상의 오류 등으로 발송되지 않더라도 법적 효력이 발생하지 않습니다.</strong></p>
<p><strong><span>○</span> 특별공급 관련한 모든 일정 및 확정자 명단은 홈페이지 공고를 통해 확인하시기 바랍니다.</strong></p>
<p>감사합니다.</p>
<p> </p>
<p><span style="color: #000000;">붙임 1. <a href="//news.seoul.go.kr/welfare/files/2025/02/67a413a13b3ae2.33460837.hwp" rel="noopener" style="color: #000000;" target="_blank"> 기관추천 포기 서약서</a></span></p>
<p><span style="color: #000000;">붙임 2. <a href="//news.seoul.go.kr/welfare/files/2025/02/67a41423360949.69362462.hwp" rel="noopener" style="color: #000000;" target="_blank"> 입주자모집공고일 변경에 따른 배점 조정 신청서</a></span></p>
<p>붙임3.  <a href="//news.seoul.go.kr/welfare/files/2025/11/6912890acbe5a1.26467834.pdf" rel="noopener" target="_blank">의왕시청역 SK VIEW IPARK_기관추천특별공급안내문</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="(일정변경)(#의왕)''의왕시청역 SK VIEW 아이파크'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안내" data-img="" data-title="(일정변경)(#의왕)''의왕시청역 SK VIEW 아이파크'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안내" data-url="https://news.seoul.go.kr/welfare/?p=574870" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574870&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574870")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574870")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574870&amp;title=%28%EC%9D%BC%EC%A0%95%EB%B3%80%EA%B2%BD%29%28%23%EC%9D%98%EC%99%95%29%27%EC%9D%98%EC%99%95%EC%8B%9C%EC%B2%AD%EC%97%AD+SK+VIEW+%EC%95%84%EC%9D%B4%ED%8C%8C%ED%81%AC%27+%EC%84%9C%EC%9A%B8%EC%8B%9C+%EC%9E%A5%EC%95%A0%EC%9D%B8+%EA%B8%B0%EA%B4%80%EC%B6%94%EC%B2%9C+%ED%8A%B9%EB%B3%84%EA%B3%B5%EA%B8%89+%EC%9D%BC%EC%A0%95+1%EC%B0%A8+%EB%B3%80%EA%B2%BD+%EC%95%88%EB%82%B4")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574870"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574870"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574870"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574870"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/handicap-news_c1/news_handicap-news-n1?queryString" title="장애인복지소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '시행사의 요청으로 ''의왕시청역 SK VIEW 아이파크'' 장애인 특별공급 일정이 변경되었습니다. ※ 신청 일자 [ 11.6.( 목 )-11.10.( 월 ) 1 5:00 까지 ( 주민센터 접 수기준 ) ] 에는 변동이 없으니 착오 없으시길 바랍니다. ''의왕시청역 SK VIEW 아이파크 '' 장애인 특별공급 일정 변경 안내 < 다 음 > 의왕시청역 SK VIEW ', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:54:18+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574865', '(일정변경)(#시흥)''시흥거모 엘가 로제비앙'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안내', '0bea70c2ce95fbbf5806a09c2fce55bb', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><span style="color: #0000ff;"><strong>시행사의 요청으로 ''시흥거모 엘가 로제비앙'' 장애인 특별공급 일정이 변경되었습니다.</strong></span></p>
<p><span style="color: #ff0000;"><strong>   ※ <span style="color: #ff0000;">신청일자</span></strong><span style="text-decoration: underline;"><span><b>[</b></span></span><u><b>11.3.(</b></u><u><b>월</b></u><u><b>)-11.5.(</b></u><u><b>수</b></u><u><b>) </b></u><u><b>15:00</b></u><u>까지 </u><span style="text-decoration: underline;"><span><b></b></span></span><span style="text-decoration: underline;"><span><strong>(</strong><b>주민센터</b></span><b> 접</b></span><u><b>수기준</b></u><u><b>)</b></u><b></b><strong><b>]</b></strong><strong>에는 변동이 없으니 착오 없으시길 바랍니다.</strong></span></p>
<p> </p>
<table>
<tbody>
<tr>
<td>
<p><strong><span style="color: #000000;"><span>''시흥거모 엘가 로제비앙</span></span></strong><strong><span style="color: #000000;"><span>''</span><span> 장애인 특별공급 일정 변경 안내</span></span></strong></p>
</td>
</tr>
</tbody>
</table>
<p>&lt; 다      음 &gt;</p>
<table>
<tbody>
<tr>
<td colspan="3">
<p><b>시흥거모 엘가 로제비앙</b></p>
</td>
</tr>
<tr>
<td>
<p>절차</p>
</td>
<td>
<p>기존</p>
</td>
<td>
<p><b>1</b><b>차 변경</b></p>
</td>
</tr>
<tr>
<td>
<p>1. 주소지 관할</p>
<p>동주민센터 방문 신청</p>
</td>
<td colspan="2">
<p>변동사항 없음</p>
<p><u><b>[</b></u><u><b>11.3.(</b></u><u><b>월</b></u><u><b>)-11.5.(</b></u><u><b>수</b></u><u><b>) </b></u><u><b>15:00</b></u><u>까지 </u><u>(</u><u>주민센터 접수기준</u><u>)</u><u><b>]</b></u></p>
</td>
</tr>
<tr>
<td>
<p>2. 입주자모집공고</p>
</td>
<td>
<p>11.14.(금)예정</p>
</td>
<td>
<p><u><b>11.28.(</b></u><u><b>금</b></u><u><b>)</b></u><u>예정</u></p>
</td>
</tr>
<tr>
<td>
<p>3. 기관추천</p>
<p>포기서약서 제출</p>
</td>
<td>
<p>11.17.(월) 16:00까지</p>
</td>
<td>
<p><u><b>12.1.(</b></u><u><b>월</b></u><u><b>) 16:00</b></u><u>까지</u></p>
</td>
</tr>
<tr>
<td>
<p>4.입주자모집공고변경에 따른 배점조정신청서 제출</p>
</td>
<td>
<p>-</p>
</td>
<td>
<p><u><b>12.1.(</b></u><u><b>월</b></u><u><b>) 16:00</b></u><u>까지</u></p>
</td>
</tr>
<tr>
<td>
<p>5. 추천자명단공고</p>
</td>
<td>
<p>11.19.(수) 16:00</p>
</td>
<td>
<p><u><b>12.3.(</b></u><u><b>수</b></u><u><b>) 16:00</b></u></p>
</td>
</tr>
<tr>
<td>
<p>6. 인터넷청약접수</p>
</td>
<td>
<p>11.24.(월) 예정</p>
</td>
<td>
<p><u><b>12.8.(</b></u><u><b>월</b></u><u><b>)</b></u> <u>예정</u></p>
</td>
</tr>
<tr>
<td>
<p>7. 당첨자 확인</p>
</td>
<td>
<p>12.2.(화) 예정</p>
</td>
<td>
<p><u><b>12.16.(</b></u><u><b>화</b></u><u><b>)</b></u> <u>예정</u></p>
</td>
</tr>
</tbody>
</table>
<div>
<p><span style="color: #ff0000;"><strong>   ※ 신청일자에는 변동이 없으니 착오 없으시길 바</strong></span><span style="color: #ff0000;"><strong>랍니다.</strong></span></p>
</div>
<p><strong><span>   ※ 분양문의 :</span>1551-1178<span></span><span>(분양가격, 공급 일정, 계약금 등의 납부시기, 입주자에 대한 융자지원 내용 등 모든 주택 관련 문의)</span></strong></p>
<p><strong><span>   ※ 청약 관련 문의 : 청약홈 콜센터(1644-7445) (기관추천 이후 청약 절차에 관한 모든 문의)</span></strong><span></span></p>
<p><span><strong>   ※ 기관추천 관련 문의 : 다산콜센터(02-120), </strong></span><span><strong>서울시청 상담지원관(02-2133-7462)</strong></span></p>
<p><strong><span>○ 상기 일정은 시행사의 사업 인허가 진행에 따라 변동 가능하며, 기타 자세한 사항은 시행사 콜센터(1551-1178)</span></strong><strong style="font-size: 12px;">를 통해 확인하시기 바랍니다.</strong></p>
<p><strong><span>○</span> 특별공급 문자 알리미 서비스와 확정자(또는 예비자)에게 송부되는 문자는 통신상의 오류 등으로 발송되지 않더라도 법적 효력이 발생하지 않습니다.</strong></p>
<p><strong><span>○</span> 특별공급 관련한 모든 일정 및 확정자 명단은 홈페이지 공고를 통해 확인하시기 바랍니다.</strong></p>
<p>감사합니다.</p>
<p> </p>
<p><span style="color: #000000;">붙임 1. <a href="//news.seoul.go.kr/welfare/files/2025/02/67a413a13b3ae2.33460837.hwp" rel="noopener" style="color: #000000;" target="_blank"> 기관추천 포기 서약서</a></span></p>
<p><span style="color: #000000;">붙임 2. <a href="//news.seoul.go.kr/welfare/files/2025/02/67a41423360949.69362462.hwp" rel="noopener" style="color: #000000;" target="_blank"> 입주자모집공고일 변경에 따른 배점 조정 신청서</a></span></p>
<p>붙임3. <a href="//news.seoul.go.kr/welfare/files/2025/11/691287d20f7060.70998820.pdf" rel="noopener" target="_blank">시흥거모 엘가 로제비앙 기관추천 특별공급 안내문</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="(일정변경)(#시흥)''시흥거모 엘가 로제비앙'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안내" data-img="" data-title="(일정변경)(#시흥)''시흥거모 엘가 로제비앙'' 서울시 장애인 기관추천 특별공급 일정 1차 변경 안내" data-url="https://news.seoul.go.kr/welfare/?p=574865" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574865&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574865")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574865")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574865&amp;title=%28%EC%9D%BC%EC%A0%95%EB%B3%80%EA%B2%BD%29%28%23%EC%8B%9C%ED%9D%A5%29%27%EC%8B%9C%ED%9D%A5%EA%B1%B0%EB%AA%A8+%EC%97%98%EA%B0%80+%EB%A1%9C%EC%A0%9C%EB%B9%84%EC%95%99%27+%EC%84%9C%EC%9A%B8%EC%8B%9C+%EC%9E%A5%EC%95%A0%EC%9D%B8+%EA%B8%B0%EA%B4%80%EC%B6%94%EC%B2%9C+%ED%8A%B9%EB%B3%84%EA%B3%B5%EA%B8%89+%EC%9D%BC%EC%A0%95+1%EC%B0%A8+%EB%B3%80%EA%B2%BD+%EC%95%88%EB%82%B4")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574865"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574865"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574865"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574865"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/handicap-news_c1/news_handicap-news-n1?queryString" title="장애인복지소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '시행사의 요청으로 ''시흥거모 엘가 로제비앙'' 장애인 특별공급 일정이 변경되었습니다. ※ 신청일자 [ 11.3.( 월 )-11.5.( 수 ) 15:00 까지 ( 주민센터 접 수기준 ) ] 에는 변동이 없으니 착오 없으시길 바랍니다. ''시흥거모 엘가 로제비앙 '' 장애인 특별공급 일정 변경 안내 < 다 음 > 시흥거모 엘가 로제비앙 절차 기존 1 차 변경 1. ', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:48:48+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574858', '(새소식2025-100)(#수원)''서수원 에피트 센트럴마린'' 서울시 장애인 특별공급 기관추천 안내', '9aa9fa785b7a4f8643cd709025927230', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><span style="color: #0000ff;"><strong>필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). </strong></span><strong>단, 예비추천자는 재추천 제한기간의 적용을 받지 않음.</strong></p>
<p><strong>※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 <span style="background-color: #ffff99;">무주택으로 인정 요청하는 경우</span></strong><span style="color: #0000ff;">[<a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">(클릭)</a><a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">「주택공급에 관한 규칙」 제53조(주택소유 여부 판정기준) 증빙자료 안내 &lt; 복지 &lt; 서울특별시 (seoul.go.kr)]</a></span><strong> 따라 반드시 증빙자료 제출</strong></p>
<p>※ 세대구성원 전원의 최근 10년간 지방세 세목별 과세증명서<strong>(재산세 주택분)</strong>를 구비하여야 함(용도 : 무주택세대 구성원 기간 확인용)</p>
<p><strong>※ 기관추천 절차</strong></p>
<table>
<tbody>
<tr>
<td colspan="3">
<p><b>서수원 에피트 센트럴마크</b></p>
</td>
</tr>
<tr>
<td>
<p><b>절차</b></p>
</td>
<td>
<p><b>일정</b></p>
</td>
<td>
<p><b>참고사항</b></p>
</td>
</tr>
<tr>
<td>
<p>1.주소지관할</p>
<p>동주민센터</p>
<p>방문 신청</p>
</td>
<td>
<p><b>11.17.(</b><b>월</b><b>)-11.19.(</b><b>수</b><b>)</b></p>
<p><b>15:00</b>까지</p>
<p>(주민센터 접수기준)</p>
</td>
<td>
<p>신청자격 : 서울시 등록 만 19세 이상 장애인으로 입주자모집공고일 현재 무주택 세대구성원이며, 서울시에 3개월 이상 계속 거주하고 있는 자</p>
</td>
</tr>
<tr>
<td>
<p>2. 입주자모집공고</p>
</td>
<td>
<p><b>11.28.(</b><b>금</b><b>) </b>예정</p>
</td>
<td>
<p>분양 주택 홈페이지 및 청약홈에서 확인 가능</p>
</td>
</tr>
<tr>
<td>
<p>3. 기관추천</p>
<p>포기서약서 제출</p>
</td>
<td>
<p><b>12.1.(</b><b>월</b><b>) 16:00</b>까지</p>
</td>
<td>
<p><u>주민센터 방문 혹은 </u><u>Fax </u><u>제출</u> (Fax : 02-768-8875)</p>
<p>[<b>발송 후 장애인자립지원과</b><b>(02-2133-9611)</b><b>로 유선 연락 필수</b>]</p>
<p>※입주자 모집공고 확인 후 신청의사 없어진 경우 제출</p>
</td>
</tr>
<tr>
<td>
<p>4. 추천자명단공고</p>
</td>
<td>
<p><b>12.3.(</b><b>수</b><b>) 16:00</b></p>
</td>
<td>
<p>추천자 개별통지 및 복지포털 홈페이지 게시</p>
<p>※서울복지포털 홈페이지 : http://wis.seoul.go.kr</p>
</td>
</tr>
<tr>
<td>
<p>5. 인터넷청약접수</p>
</td>
<td>
<p><b>12.8.(</b><b>월</b><b>) </b>예정</p>
</td>
<td>
<p>청약홈 홈페이지를 통한 인터넷 청약(공인인증서 필요)</p>
</td>
</tr>
<tr>
<td>
<p>6. 당첨자 발표일</p>
</td>
<td>
<p><b>M1: 12.17.(</b><b>수</b><b>),</b></p>
<p><b>M2: 12.6.(</b><b>화</b><b>) </b><b>예정</b></p>
</td>
<td>
<p>청약홈 홈페이지 통한 발표 (문의: 1644-7445)</p>
</td>
</tr>
</tbody>
</table>
<p><span><strong>•특별공급 기관추천 신청 자격</strong> : 1. 신청인(장애</span><span>인 본인)이 만 19세 이상 성년</span></p>
<p><span>                                      2. 신청인(장애인 본인)이 서울시에 3개월 이상 계속하여 거주하고 있는 자 </span></p>
<p><span>                                      3. 입주자모집공고일 현재 세대구성원 모두 무주택(주택공급에 관한 규칙 제2조4항, 제4조 5항, </span><span>제35조) 위 3가지 조건을 모두 충족한 자</span></p>
<p><strong>•특별공급 기관추천 선정 기준</strong> : 우선순위 배점기준표(첨부파일 붙임1 참고)에 의거하여 고득점자를 선정</p>
<p><strong>•구비서류</strong></p>
<table>
<tbody>
<tr>
<td> </td>
<td>구비서류</td>
</tr>
<tr>
<td style="text-align: left;">전체 신청자 구비서류</td>
<td style="text-align: left;">
<p>1. 첨부파일 붙임1 특별공급신청서류[특별공급 신청서, 장애인 특별공급 우선순위 배점기준표, 개인정보 동의서, 무주택서약서]</p>
<p>2. 주민등록표등본</p>
<p>3. 주민등록표초본</p>
<p>4. 가족관계증명서</p>
<p>5. 세대구성원 전원의 지방세 세목별 과세증명서[‘전국’단위/재산세(주택) 항목/최근10년치로 조회]</p>
<p>  ※주민센터에서 발급 가능, 위임하여 발급할 경우 <span style="font-size: 12px;">''위임장'' 및 ''위임한 자의 신분증과 도장'' 지참</span></p>
</td>
</tr>
<tr>
<td>해당자 구비서류</td>
<td>
<p style="text-align: left;">1. 첨부파일 붙임1 특별공급신청서류 中 위임장(배우자, 직계존비속에게 위임할 경우 필수 제출)</p>
<p style="text-align: left;">2. 등기사항증명서</p>
<p style="text-align: left;">    [<strong>지방세(주택분 재산세 항목) 납부자의 경우 필수 제출</strong>. 주택을 여러 번 매각한 경우 마지막에 매각한 주택에 대해서만 제출.]</p>
<p>    [주민센터 무인민원 발급기 통해 발급 가능한지 해당 주민센터 확인, 대법원인터넷등기소(http://www.iros.go.kr) 통한 온라인 발급 가능]</p>
</td>
</tr>
<tr>
<td style="text-align: left;"><strong>신청 포기자 구비서류</strong></td>
<td>
<p style="text-align: left;">1.<span> <strong>기관추천 포기 서약서 [<b>12.1.(</b><b>월</b><b>) 16:00</b>까지 </strong></span><span><strong>주민센터 제출 또는 Fax제출]</strong><br/></span><span>* <strong>팩스번호 : 02-768-8875 </strong> 발송 시 <strong>장애인자립지원과 유선 연락 필수(02-2133-7462)</strong></span></p>
</td>
</tr>
</tbody>
</table>
<p> </p>
<p><b><strong>※</strong> </b><b>특별공급 개요</b></p>
<p>- 특별공급 대상 : 서수원 에피트 센트럴마크 (경기도 수원시 권선구 당수동 3001, 3002번지 일원)</p>
<p>- 특별공급 세대 : 3세대 (서울시 고득점자 추천, 장애인 특별공급 배점 확인)</p>
<table>
<tbody>
<tr>
<td colspan="2">
<p><b>블록</b></p>
</td>
<td>
<p><b>M1</b></p>
</td>
<td colspan="2">
<p><b>M2</b></p>
</td>
<td rowspan="2">
<p><b>합계</b></p>
</td>
</tr>
<tr>
<td colspan="2">
<p><b>타입</b></p>
</td>
<td>
<p><b>74</b></p>
</td>
<td>
<p><b>74</b></p>
</td>
<td>
<p><b>84A</b></p>
</td>
</tr>
<tr>
<td rowspan="2">
<p><b>추천</b></p>
</td>
<td>
<p><b>확정</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>3</b></p>
</td>
</tr>
<tr>
<td>
<p><b>예비</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>15</b></p>
</td>
</tr>
</tbody>
</table>
<p>- 분양문의 :<strong><span style="background-color: #ffff00; color: #0000ff;"> 1899-2888</span></strong></p>
<p> </p>
<p class="HStyle0"><strong><span style="line-height: 160%; letter-spacing: -0.05em; font-family: ''맑은 고딕''; font-size: 12pt; position: relative;">• 관련 문의 </span></strong></p>
<p><strong><span>   ※ 분양문의:<span style="background-color: #ffff00; color: #0000ff;"> 1899-2888</span></span></strong><strong style="font-size: 12px;">(분양가격, 공급 일정, 계약금 등의 납부시기, 입주자에 대한 융자지원 내용 등 모든 주택 관련 문의)</strong></p>
<p><strong><span>   ※ 청약 관련 문의 : 청약홈 콜센터(1644-7445) (기관추천 이후 청약 절차에 관한 모든 문의)</span></strong><span></span></p>
<p><span><strong>   ※ 기관추천 관련 문의 : 다산콜센터(02-120), </strong></span><span><strong>서울시청 상담지원관(02-2133-7462)</strong></span></p>
<p> </p>
<div>
<p><span><strong><em>※신청 시 유의사항 안내</em></strong></span></p>
<p><span>○ 7월부터 시행되는 ''장애인 특별공급 위임장 작성 가능 조건 및 무주택 기간 산정 변경 안내''를 확인부탁드립니다.</span></p>
<p><span>○ 장애인 특별공급 주의사항</span></p>
<p>당첨자 발표 이후라도 주택소유 여부, 수도권 거주요건, 재당첨 제한 등의 신청자격에대하여 확인한 결과 부적격자(공급대상에서 제외되는 자)로 판명되거나 당첨자 서류 제출일에 당첨자 서류를 제출하지 아니할 경우에는 불이익(계약체결 불가, 일정기간 입주자저축 사용 및 입주자선정 제한 등)을 받으니 반드시 입주자모집공고문의 신청 자격, 기준, 일정, 방법, 유의사항 등을 정확히 확인 후 신청하시기 바랍니다.(상세사항 붙임 안내문 참고 혹은<strong><span style="background-color: #ffff00; color: #0000ff;"> 1899-2888</span></strong><span style="font-size: 12px;">전화 문의)</span></p>
<p><span>○ 최근 속칭 브로커(분양권 불법 명의대여 알선)에게 속아 일정 금액을 받고 분양권 명의를 대여해주는 사례가 있습니다.</span></p>
<p><span>     브로커는 물론 명의를 대여해주신 분들께서도 「주택법」 위반으로 처벌받을 수 있으니 주의하시기 바랍니다.</span></p>
<p><span>     불법 명의대여로 추천받은 사례가 발견되는 경우, 수사기관에 고발대상이 되며, 기관추천 기회가 박탈됨을 알려드립니다.</span></p>
<p><span>     불법 명의대여 신고 : <strong>서울시 장애인자립지원과 또는 서울시 민생사법경찰단(02-2133-8883)</strong></span></p>
</div>
<div>
<p><span>○ 기초수급, 차상위계층, 장애인연금 대상자는 분양권 계약 시, 정부 보조금이 중지될 수 있으니 이 점 고려하시어 신청해주시기 </span><span>바랍니다.</span></p>
<p>○ <strong><span style="background-color: #ffffff;">예비자 추첨방식 :</span></strong>기관추천 특별공급 당첨 대상자(확정자)가 청약 신청일에 신청을 하지 않은 경우와 특정유형의 특별공급에서 미달이 발생한 경우에 해당 물량은 <span style="text-decoration: underline;">기관추천 예비자와 전체 특별공급 신청자 중 낙첨자를 대상</span>으로 추첨의 방법으로 선정하게 됩니다.(관련 상세문의:<strong><span style="background-color: #ffff00; color: #0000ff;">1644-7445</span></strong>)</p>
<p><span>○ 임대주택 거주자는 분양권 계약 시 「주택공급에 관한 규칙」 개정(분양권은 주택소유자로 간주)으로 임대주택 거주자격이 박탈될 수 </span><span>있습니다.</span></p>
<p>○ 장애인 특별공급 기관추천은 ⌈주택공급에 관한 규칙⌋ 및 주관부처 유권해석에 따라 자격 요건을 판단합니다. 따라서 이에 해당하지 않는 것으로 판별될 경우 신청이 반려되거나 직권으로 정정될 수 있으니 이점 유의하시기 바랍니다.(주택공급에관한규칙 관련 문의:1599-0001)</p>
<p><span>○ 서울시 장애인 특별공급은 &lt;서울복지포털&gt; 홈페이지 공지를 통해 정확한 일정이 공고됩니다. </span></p>
<p><span>     <strong>특별공급 문자알리미 서비스는 통신상의 오류 등으로 발송되지 않더라도 법적인 효력이 없으니, </strong></span><strong>홈페이지를 통해 공지를 수시로 확인하여 주시기 바랍니다.</strong></p>
<p>붙임1.  <a href="//news.seoul.go.kr/welfare/files/2025/07/688821c986dcb0.64140675.zip" rel="noopener" target="_blank">특별공급 신청서류 및 배점기준표(2025)</a></p></div>
<p>붙임2. <a href="//news.seoul.go.kr/welfare/files/2025/11/691285a7d9d719.74707776.hwp" rel="noopener" target="_blank"> 서수원 에피트 센트럴마크_기관추천 특별공급 안내문</a><a href="//news.seoul.go.kr/welfare/files/2025/08/68947eceb2d229.32831662.pdf" rel="noopener" target="_blank"></a></p>
<p>붙임3.  <a href="//news.seoul.go.kr/welfare/files/2025/06/6861e1bf6df0f6.13148985.hwpx" rel="noopener" target="_blank">구비서류 검토 및 우선순위 배점기준표 작성 유의사항</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="(새소식2025-100)(#수원)''서수원 에피트 센트럴마린'' 서울시 장애인 특별공급 기관추천 안내" data-img="" data-title="(새소식2025-100)(#수원)''서수원 에피트 센트럴마린'' 서울시 장애인 특별공급 기관추천 안내" data-url="https://news.seoul.go.kr/welfare/?p=574858" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574858&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574858")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574858")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574858&amp;title=%28%EC%83%88%EC%86%8C%EC%8B%9D2025-100%29%28%23%EC%88%98%EC%9B%90%29%27%EC%84%9C%EC%88%98%EC%9B%90+%EC%97%90%ED%94%BC%ED%8A%B8+%EC%84%BC%ED%8A%B8%EB%9F%B4%EB%A7%88%EB%A6%B0%27+%EC%84%9C%EC%9A%B8%EC%8B%9C+%EC%9E%A5%EC%95%A0%EC%9D%B8+%ED%8A%B9%EB%B3%84%EA%B3%B5%EA%B8%89+%EA%B8%B0%EA%B4%80%EC%B6%94%EC%B2%9C+%EC%95%88%EB%82%B4")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574858"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574858"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574858"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574858"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/handicap-news_c1/news_handicap-news-n1?queryString" title="장애인복지소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). 단, 예비추천자는 재추천 제한기간의 적용을 받지 않음. ※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 무', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:42:03+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/citybuild/archives/529624', '2025년 대상지 공모형 민간투자사업(민관동행사업) 공모 공고', 'a4d0bfd326ae4bd75937f4a48359f140', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><img alt="사본 -251102-민관동행사업-기획제안공모-포스터-시안02 (1)" class="alignnone size-full wp-image-529627" decoding="async" fetchpriority="high" height="1684" sizes="(max-width: 1191px) 100vw, 1191px" src="//news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924.jpg" srcset="https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924.jpg 1191w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-212x300.jpg 212w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-724x1024.jpg 724w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-141x200.jpg 141w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-768x1086.jpg 768w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-1086x1536.jpg 1086w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-55x78.jpg 55w, https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924-152x215.jpg 152w" width="1191"/></p>
<p> </p>
<p>서울시는 저이용 시유지에 민간의 창의성과 자본을 결합하여 시 재정 부담 없이 사회기반시설을 공급하는</p>
<p><b>2025년 ''대상지 공모형 민간투자사업(민관동행사업)''</b> 공모를 11월 11일(화) 공고합니다.</p>
<p> </p>
<p>본 사업은 「사회기반시설에 대한 민간투자법」을 근거로 하는 혁신적인 사업 방식으로</p>
<p>저이용 공공자원을 시민 편익 중심의 복합 거점으로 전환하는 것을 목표로 합니다.</p>
<p> </p>
<p>특히 이번 공모는 초고령사회에 대응하는 ''9988 서울 프로젝트''의 일환으로 <b>중산층 시니어주택</b>을 공급하고</p>
<p><b>어린이 특화 복합문화시설</b>을 도입하여 육아를 지원하는 데 중점을 둡니다.</p>
<p> </p>
<p>세부사항은 서울시 ''프로젝트서울'' 홈페이지(<a href="https://project.seoul.go.kr/">project.seoul.go.kr</a>)에 게시된 공모지침을 통해 확인할 수 있습니다.</p>
<p>창의적인 아이디어를 가진 민간 사업자 여러분의 많은 관심과 참여 바랍니다.</p>
<h5> </h5>
<h3><strong>♦ 공모 개요</strong></h3>
<p> </p>
<ul>
<li>
<p><b>공 모 명:</b> 2025년 ''대상지 공모형 민간투자사업(민관동행사업)'' 공모</p>
</li>
<li>
<p><b>사업 방식:</b> 생활SOC 중심의 수익형 민자사업(BTO)</p>
</li>
<li>
<p><b>주요 내용</b></p>
<ul>
<li>
<p>저이용 시유지를 활용한 시민 편익 중심의 복합 거점 조성</p>
</li>
<li>
<p>중산층 시니어주택, 어린이 특화 복합문화시설 등 정책적 사회기반시설 공급</p>
</li>
<li>
<p>지역사회와 개발이익을 공유하는 ''지역 상생리츠(REITs)'' 방식 제안 가능</p>
</li>
</ul>
</li>
</ul>
<h3> </h3>
<h3><strong>♦</strong><strong> 주요 공모 일정</strong></h3>
<p> </p>
<ul>
<li>
<p><b>공모 공고:</b> 2025. 11. 11.(화)</p>
</li>
<li>
<p><b>참가 등록:</b> 2025. 11. 11.(화) 09:00  ~ 11. 21.(금) 17:00까지</p>
</li>
<li>
<p><b>사업설명회:</b> 2025. 11. 17.(월) (※ 세부 시간 및 장소는 공모지침 참고)</p>
</li>
<li>
<p><b>제안서 접수:</b> 2026. 1. 9.(금) 17:00까지</p>
</li>
<li>
<p><b>우수제안자 선정:</b> 2026년 2월 중 (예정)</p>
</li>
</ul>
<p> </p>
<p> </p>
<p> </p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="2025년 대상지 공모형 민간투자사업(민관동행사업) 공모 공고" data-img="" data-title="2025년 대상지 공모형 민간투자사업(민관동행사업) 공모 공고" data-url="https://news.seoul.go.kr/citybuild/?p=529624" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fcitybuild%2F%3Fp%3D529624&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fcitybuild%2F%3Fp%3D529624")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fcitybuild%2F%3Fp%3D529624")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fcitybuild%2F%3Fp%3D529624&amp;title=2025%EB%85%84+%EB%8C%80%EC%83%81%EC%A7%80+%EA%B3%B5%EB%AA%A8%ED%98%95+%EB%AF%BC%EA%B0%84%ED%88%AC%EC%9E%90%EC%82%AC%EC%97%85%28%EB%AF%BC%EA%B4%80%EB%8F%99%ED%96%89%EC%82%AC%EC%97%85%29+%EA%B3%B5%EB%AA%A8+%EA%B3%B5%EA%B3%A0")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/citybuild/?p=529624"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="529624"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/citybuild/archives/529624"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/citybuild/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/citybuild/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="23"/>
<input name="post_id" type="hidden" value="529624"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '서울시는 저이용 시유지에 민간의 창의성과 자본을 결합하여 시 재정 부담 없이 사회기반시설을 공급하는 2025년 ''대상지 공모형 민간투자사업(민관동행사업)'' 공모를 11월 11일(화) 공고합니다. 본 사업은 「사회기반시설에 대한 민간투자법」을 근거로 하는 혁신적인 사업 방식으로 저이용 공공자원을 시민 편익 중심의 복합 거점으로 전환하는 것을 목표로 합니다. ', '1100000000', 'https://news.seoul.go.kr/citybuild/files/2025/11/690da5e5b49b74.16480924.jpg', '2025-11-11 09:15:34+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574840', '(새소식2025-99)(#남양주)''남양주왕숙 B-17 블록'' 서울시 장애인 기관추천 특별공급 안내', 'd9b6d9816a152db526d7bfe6a9660d63', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><span style="color: #0000ff;"><strong>필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). </strong></span><strong>단, 예비추천자는 재추천 제한기간의 적용을 받지 않음.</strong></p>
<p><strong>※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 <span style="background-color: #ffff99;">무주택으로 인정 요청하는 경우</span></strong><span style="color: #0000ff;">[<a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">(클릭)</a><a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">「주택공급에 관한 규칙」 제53조(주택소유 여부 판정기준) 증빙자료 안내 &lt; 복지 &lt; 서울특별시 (seoul.go.kr)]</a></span><strong> 따라 반드시 증빙자료 제출</strong></p>
<p>※ 세대구성원 전원의 최근 10년간 지방세 세목별 과세증명서<strong>(재산세 주택분)</strong>를 구비하여야 함(용도 : 무주택세대 구성원 기간 확인용)</p>
<p><strong>※ 기관추천 절차</strong></p>
<table>
<tbody>
<tr>
<td colspan="3">
<p><b>남양주왕숙 </b><b>B-17</b><b>블록</b></p>
</td>
</tr>
<tr>
<td>
<p><b>절차</b></p>
</td>
<td>
<p><b>일정</b></p>
</td>
<td>
<p><b>참고사항</b></p>
</td>
</tr>
<tr>
<td>
<p>1.주소지관할</p>
<p>동주민센터</p>
<p>방문 신청</p>
</td>
<td>
<p><b>11.17.(</b><b>월</b><b>)-11.19.(</b><b>수</b><b>)</b></p>
<p><b>15:00</b>까지</p>
<p>(주민센터 접수기준)</p>
</td>
<td>
<p>신청자격 : 서울시 등록 만 19세 이상 장애인으로 입주자모집공고일 현재 무주택 세대구성원이며, 서울시에 3개월 이상 계속 거주하고 있는 자</p>
</td>
</tr>
<tr>
<td>
<p>2. 입주자모집공고</p>
</td>
<td>
<p><b>11</b><b>월 말 </b>예정</p>
</td>
<td>
<p>분양 주택 홈페이지 및 LH청약플러스에서 확인 가능</p>
</td>
</tr>
<tr>
<td>
<p>3. 기관추천</p>
<p>포기서약서 제출</p>
</td>
<td>
<p><b>12.1.(</b><b>월</b><b>) 16:00</b>까지</p>
</td>
<td>
<p><u>주민센터 방문 혹은 </u><u>Fax </u><u>제출</u> (Fax : 02-768-8875)</p>
<p>[<b>발송 후 장애인자립지원과</b><b>(02-2133-9611)</b><b>로 유선 연락 필수</b>]</p>
<p>※입주자 모집공고 확인 후 신청의사 없어진 경우 제출</p>
</td>
</tr>
<tr>
<td>
<p>4. 추천자명단공고</p>
</td>
<td>
<p><b>12.3.(</b><b>수</b><b>) 16:00</b></p>
</td>
<td>
<p>추천자 개별통지 및 복지포털 홈페이지 게시</p>
<p>※서울복지포털 홈페이지 : http://wis.seoul.go.kr</p>
</td>
</tr>
<tr>
<td>
<p>5. 인터넷청약접수</p>
</td>
<td>
<p><b>12</b><b>월 중 </b>예정</p>
</td>
<td>
<p>LH청약플러스 홈페이지를 통한 인터넷 청약(공인인증서 필요)</p>
</td>
</tr>
<tr>
<td>
<p>6. 당첨자 발표일</p>
</td>
<td>
<p><b>12</b><b>월 중 </b>예정</p>
</td>
<td>
<p>LH청약플러스 홈페이지 통한 발표 (문의: 1600-1004)</p>
</td>
</tr>
</tbody>
</table>
<p><span><strong>•특별공급 기관추천 신청 자격</strong> : 1. 신청인(장애</span><span>인 본인)이 만 19세 이상 성년</span></p>
<p><span>                                      2. 신청인(장애인 본인)이 서울시에 3개월 이상 계속하여 거주하고 있는 자 </span></p>
<p><span>                                      3. 입주자모집공고일 현재 세대구성원 모두 무주택(주택공급에 관한 규칙 제2조4항, 제4조 5항, </span><span>제35조) 위 3가지 조건을 모두 충족한 자</span></p>
<p><strong>•특별공급 기관추천 선정 기준</strong> : 우선순위 배점기준표(첨부파일 붙임1 참고)에 의거하여 고득점자를 선정</p>
<p><strong>•구비서류</strong></p>
<table>
<tbody>
<tr>
<td> </td>
<td>구비서류</td>
</tr>
<tr>
<td style="text-align: left;">전체 신청자 구비서류</td>
<td style="text-align: left;">
<p>1. 첨부파일 붙임1 특별공급신청서류[특별공급 신청서, 장애인 특별공급 우선순위 배점기준표, 개인정보 동의서, 무주택서약서]</p>
<p>2. 주민등록표등본</p>
<p>3. 주민등록표초본</p>
<p>4. 가족관계증명서</p>
<p>5. 세대구성원 전원의 지방세 세목별 과세증명서[‘전국’단위/재산세(주택) 항목/최근10년치로 조회]</p>
<p>  ※주민센터에서 발급 가능, 위임하여 발급할 경우 <span style="font-size: 12px;">''위임장'' 및 ''위임한 자의 신분증과 도장'' 지참</span></p>
</td>
</tr>
<tr>
<td>해당자 구비서류</td>
<td>
<p style="text-align: left;">1. 첨부파일 붙임1 특별공급신청서류 中 위임장(배우자, 직계존비속에게 위임할 경우 필수 제출)</p>
<p style="text-align: left;">2. 등기사항증명서</p>
<p style="text-align: left;">    [<strong>지방세(주택분 재산세 항목) 납부자의 경우 필수 제출</strong>. 주택을 여러 번 매각한 경우 마지막에 매각한 주택에 대해서만 제출.]</p>
<p>    [주민센터 무인민원 발급기 통해 발급 가능한지 해당 주민센터 확인, 대법원인터넷등기소(http://www.iros.go.kr) 통한 온라인 발급 가능]</p>
</td>
</tr>
<tr>
<td style="text-align: left;"><strong>신청 포기자 구비서류</strong></td>
<td>
<p style="text-align: left;">1.<span> <strong>기관추천 포기 서약서 [<b>12.1.(</b><b>월</b><b>) 16:00</b>까지 </strong></span><span><strong>주민센터 제출 또는 Fax제출]</strong><br/></span><span>* <strong>팩스번호 : 02-768-8875 </strong> 발송 시 <strong>장애인자립지원과 유선 연락 필수(02-2133-7462)</strong></span></p>
</td>
</tr>
</tbody>
</table>
<p> </p>
<p><b><strong>※</strong> </b><b>특별공급 개요</b></p>
<p>- 특별공급 대상 : 남양주왕숙 B-17블록 (경기도 남양주시 남양주왕숙지구 B-17블록)</p>
<p>- 특별공급 세대 : 2세대 (서울시 고득점자 추천, 장애인 특별공급 배점 확인)</p>
<table>
<tbody>
<tr>
<td colspan="2">
<p><b>타입</b></p>
</td>
<td>
<p><b>74</b></p>
</td>
<td>
<p><b>84</b></p>
</td>
<td>
<p><b>합계</b></p>
</td>
</tr>
<tr>
<td rowspan="2">
<p><b>추천</b></p>
</td>
<td>
<p><b>확정</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>2</b></p>
</td>
</tr>
<tr>
<td>
<p><b>예비</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>10</b></p>
</td>
</tr>
</tbody>
</table>
<p>- 분양문의 :<strong><span style="background-color: #ffff00; color: #0000ff;"> 031-573-6424</span></strong></p>
<p> </p>
<p class="HStyle0"><strong><span style="line-height: 160%; letter-spacing: -0.05em; font-family: ''맑은 고딕''; font-size: 12pt; position: relative;">• 관련 문의 </span></strong></p>
<p><strong><span>   ※ 분양문의:<span style="background-color: #ffff00; color: #0000ff;"> 031-573-6424</span></span></strong><strong style="font-size: 12px;">(분양가격, 공급 일정, 계약금 등의 납부시기, 입주자에 대한 융자지원 내용 등 모든 주택 관련 문의)</strong></p>
<p><strong><span>   ※ 청약 관련 문의 : LH청약플러스</span></strong><strong><span> 콜센터(1600-1004) (기관추천 이후 청약 절차에 관한 모든 문의)</span></strong><span></span></p>
<p><span><strong>   ※ 기관추천 관련 문의 : 다산콜센터(02-120), </strong></span><span><strong>서울시청 상담지원관(02-2133-7462)</strong></span></p>
<p> </p>
<div>
<p><span><strong><em>※신청 시 유의사항 안내</em></strong></span></p>
<p><span>○ 7월부터 시행되는 ''장애인 특별공급 위임장 작성 가능 조건 및 무주택 기간 산정 변경 안내''를 확인부탁드립니다.</span></p>
<p><span>○ 장애인 특별공급 주의사항</span></p>
<p>당첨자 발표 이후라도 주택소유 여부, 수도권 거주요건, 재당첨 제한 등의 신청자격에대하여 확인한 결과 부적격자(공급대상에서 제외되는 자)로 판명되거나 당첨자 서류 제출일에 당첨자 서류를 제출하지 아니할 경우에는 불이익(계약체결 불가, 일정기간 입주자저축 사용 및 입주자선정 제한 등)을 받으니 반드시 입주자모집공고문의 신청 자격, 기준, 일정, 방법, 유의사항 등을 정확히 확인 후 신청하시기 바랍니다.(상세사항 붙임 안내문 참고 혹은<strong><span style="background-color: #ffff00; color: #0000ff;"> 031-573-6424</span></strong><span style="font-size: 12px;">전화 문의)</span></p>
<p><span>○ 최근 속칭 브로커(분양권 불법 명의대여 알선)에게 속아 일정 금액을 받고 분양권 명의를 대여해주는 사례가 있습니다.</span></p>
<p><span>     브로커는 물론 명의를 대여해주신 분들께서도 「주택법」 위반으로 처벌받을 수 있으니 주의하시기 바랍니다.</span></p>
<p><span>     불법 명의대여로 추천받은 사례가 발견되는 경우, 수사기관에 고발대상이 되며, 기관추천 기회가 박탈됨을 알려드립니다.</span></p>
<p><span>     불법 명의대여 신고 : <strong>서울시 장애인자립지원과 또는 서울시 민생사법경찰단(02-2133-8883)</strong></span></p>
</div>
<div>
<p><span>○ 기초수급, 차상위계층, 장애인연금 대상자는 분양권 계약 시, 정부 보조금이 중지될 수 있으니 이 점 고려하시어 신청해주시기 </span><span>바랍니다.</span></p>
<p>○ <strong><span style="background-color: #ffffff;">예비자 추첨방식 :</span></strong>기관추천 특별공급 당첨 대상자(확정자)가 청약 신청일에 신청을 하지 않은 경우와 특정유형의 특별공급에서 미달이 발생한 경우에 해당 물량은 <span style="text-decoration: underline;">기관추천 예비자와 전체 특별공급 신청자 중 낙첨자를 대상</span>으로 추첨의 방법으로 선정하게 됩니다.(관련 상세문의:<strong><span style="background-color: #ffff00; color: #0000ff;">1600-1004</span></strong>)</p>
<p><span>○ 임대주택 거주자는 분양권 계약 시 「주택공급에 관한 규칙」 개정(분양권은 주택소유자로 간주)으로 임대주택 거주자격이 박탈될 수 </span><span>있습니다.</span></p>
<p>○ 장애인 특별공급 기관추천은 ⌈주택공급에 관한 규칙⌋ 및 주관부처 유권해석에 따라 자격 요건을 판단합니다. 따라서 이에 해당하지 않는 것으로 판별될 경우 신청이 반려되거나 직권으로 정정될 수 있으니 이점 유의하시기 바랍니다.(주택공급에관한규칙 관련 문의:1599-0001)</p>
<p><span>○ 서울시 장애인 특별공급은 &lt;서울복지포털&gt; 홈페이지 공지를 통해 정확한 일정이 공고됩니다. </span></p>
<p><span>     <strong>특별공급 문자알리미 서비스는 통신상의 오류 등으로 발송되지 않더라도 법적인 효력이 없으니, </strong></span><strong>홈페이지를 통해 공지를 수시로 확인하여 주시기 바랍니다.</strong></p>
<p>붙임1.  <a href="//news.seoul.go.kr/welfare/files/2025/07/688821c986dcb0.64140675.zip" rel="noopener" target="_blank">특별공급 신청서류 및 배점기준표(2025)</a></p></div>
<p>붙임2. <a href="//news.seoul.go.kr/welfare/files/2025/11/691283ed9ffa70.47152544.hwp" rel="noopener" target="_blank"> 남양주왕숙 B-17블록 기관추천 안내문</a><a href="//news.seoul.go.kr/welfare/files/2025/08/68947eceb2d229.32831662.pdf" rel="noopener" target="_blank"></a></p>
<p>붙임3.  <a href="//news.seoul.go.kr/welfare/files/2025/06/6861e1bf6df0f6.13148985.hwpx" rel="noopener" target="_blank">구비서류 검토 및 우선순위 배점기준표 작성 유의사항</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="(새소식2025-99)(#남양주)''남양주왕숙 B-17 블록'' 서울시 장애인 기관추천 특별공급 안내" data-img="" data-title="(새소식2025-99)(#남양주)''남양주왕숙 B-17 블록'' 서울시 장애인 기관추천 특별공급 안내" data-url="https://news.seoul.go.kr/welfare/?p=574840" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574840&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574840")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574840")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574840&amp;title=%28%EC%83%88%EC%86%8C%EC%8B%9D2025-99%29%28%23%EB%82%A8%EC%96%91%EC%A3%BC%29%27%EB%82%A8%EC%96%91%EC%A3%BC%EC%99%95%EC%88%99+B-17+%EB%B8%94%EB%A1%9D%27+%EC%84%9C%EC%9A%B8%EC%8B%9C+%EC%9E%A5%EC%95%A0%EC%9D%B8+%EA%B8%B0%EA%B4%80%EC%B6%94%EC%B2%9C+%ED%8A%B9%EB%B3%84%EA%B3%B5%EA%B8%89+%EC%95%88%EB%82%B4")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574840"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574840"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574840"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574840"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/handicap-news_c1/news_handicap-news-n1?queryString" title="장애인복지소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). 단, 예비추천자는 재추천 제한기간의 적용을 받지 않음. ※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 무', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:34:15+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/env/archives/565249', '소화기에도 유효기간이 있다? 폐소화기 버리는 방법', '0b95916c2defc4287a5b3585eafd1c61', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><img alt="251107_기후환경본부_에코의 모든 것_폐소화기 처리 방법_시안_v1_01" class="alignnone size-large wp-image-565254" decoding="async" fetchpriority="high" height="1024" sizes="(max-width: 819px) 100vw, 819px" src="//news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-819x1024.png" srcset="https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-819x1024.png 819w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-240x300.png 240w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-160x200.png 160w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-768x960.png 768w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-1229x1536.png 1229w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-1638x2048.png 1638w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-62x78.png 62w, https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-172x215.png 172w" style="font-style: inherit; font-weight: inherit;" width="819"/></p>
<p> </p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-09b2cd70-dfa5-4e81-9510-37e292f189cd"><span class="se-fs- se-ff-nanumsquare" id="SE-0091bf85-1e4a-4bf9-b617-e5a103180129"><b>11월 9일은 소방의 날!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-de4a2919-41cf-4e15-9141-026371c14ef5"><span class="se-fs-fs19 se-ff-nanumsquare" id="SE-8abcfdc7-209f-4212-acbe-2110232a7b78"><b>소화기에도 유효기간이 있다고?</b></span></p>
<p> </p>
<p><img alt="251107_기후환경본부_에코의 모든 것_폐소화기 처리 방법_시안_v1_02" class="alignnone size-large wp-image-565255" decoding="async" height="1024" sizes="(max-width: 819px) 100vw, 819px" src="//news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-819x1024.png" srcset="https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-819x1024.png 819w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-240x300.png 240w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-160x200.png 160w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-768x960.png 768w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-1229x1536.png 1229w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-1638x2048.png 1638w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-62x78.png 62w, https://news.seoul.go.kr/env/files/2025/11/691193d4ef87b2.17400173-172x215.png 172w" style="font-family: inherit; font-style: inherit; font-weight: inherit;" width="819"/></p>
<p> </p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-3c1642e5-218b-42b4-8fb8-44782523efdb"><span class="se-fs- se-ff-nanumsquare" id="SE-a3563f46-c9e8-40e9-a6e2-25f1b6951a27">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-a5ac91d7-6344-4a4a-886c-cf846a3097ba"><span class="se-fs-fs19 se-ff-nanumsquare" id="SE-87c43ae6-4e84-4375-93dd-f9dde60dbf04"><b>소화기의 유효기간은 10년?</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-70bf3674-5086-459c-abec-20db793e9c68"><span class="se-fs- se-ff-nanumsquare" id="SE-41ef8760-b594-4ad1-ad3f-a8d9f4da32de">소화기의 유효기간은 제조 연월로부터 10년으로,</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-11231b97-987e-4894-883a-aae074abfddb"><span class="se-fs- se-ff-nanumsquare" id="SE-286de066-4c1a-431e-ae48-ba1f1c105fe3"><b>''소방시설 설치 및 관리에 관한 법률''</b></span><span class="se-fs- se-ff-nanumsquare" id="SE-12fe4880-2d8a-4e9b-89fd-5b37d7268273">에 따라 </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-2879003f-02d1-4a6d-87d3-ead6090d67ae"><span class="se-fs-fs16 se-ff-nanumsquare" id="SE-eb8b9ed5-fcc2-4e1a-826e-9a55999292d5"><b>10년이 지난 분말 소화기는 폐기해야 해요. </b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-cc1fd3e0-fadc-4cae-bdc5-f199686876bf"><span class="se-fs- se-ff-nanumsquare" id="SE-90584b31-caf7-435c-b718-c5128d4754e6">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-443fa924-88ed-4691-97f0-5160e6885e59"><span class="se-fs- se-ff-nanumsquare" id="SE-960a003c-edae-455e-a842-3b4cb897f433">단, 한국소방산업기술원으로부터 성능 확인을 받은 경우 </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-16da4944-5a65-42c0-8e95-4c3cec667cab"><span class="se-fs- se-ff-nanumsquare" id="SE-dca57dd0-5e81-4c33-b0b4-17628dfaa537"><b>1회에 한하여 3년을 연장하여 사용</b></span><span class="se-fs- se-ff-nanumsquare" id="SE-57b2cfe2-d835-415b-9d12-5bada009b4c1">할 수 있어요. </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-759f33a3-7e42-4b5f-b236-47fb1cc64d86"><span class="se-fs- se-ff-nanumsquare" id="SE-8df7639f-9076-4841-93f1-afb53bfc2947">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-fc4ab388-971d-4fe5-bc2b-95a9cf2e9f3a"><span class="se-fs- se-ff-nanumsquare" id="SE-6ea971a4-5322-4c5a-a2d6-72fc17cdb1e1"><b>유효기간이 지나지 않았더라도 </b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-d2ab0bd4-5e83-406b-8ec1-19738cdb4ebb"><span class="se-fs- se-ff-nanumsquare" id="SE-d1861074-6e12-4247-8679-661e5d308451"><b>1️⃣호스, 안전핀 등 외관의 부식이 심하거나 </b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-aaf1cee2-b92c-437d-b320-a82da6abdd5c"><span class="se-fs- se-ff-nanumsquare" id="SE-3832f9dc-31a0-4c76-b8dd-05e12814ea9f"><b>2️⃣압력계 바늘이 ''빨간색, 노란색'' 영역에 있으면 </b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-bc21efc2-1c74-414e-94ef-95a8ae19a0c5"><span class="se-fs- se-ff-nanumsquare" id="SE-04090695-3b3d-40c6-a7fc-f540b00432be">폐기해야 해요!</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-71f2f95b-da04-4f8c-b92e-9c54f00d56ad"><span class="se-fs- se-ff-nanumsquare" id="SE-2f084848-677d-4f25-877d-065ba516e8de">​</span></p>
<p> </p>
<p><img alt="251107_기후환경본부_에코의 모든 것_폐소화기 처리 방법_시안_v1_03" class="alignnone size-large wp-image-565251" decoding="async" height="1024" sizes="(max-width: 819px) 100vw, 819px" src="//news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-819x1024.png" srcset="https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-819x1024.png 819w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-240x300.png 240w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-160x200.png 160w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-768x960.png 768w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-1229x1536.png 1229w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-1638x2048.png 1638w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-62x78.png 62w, https://news.seoul.go.kr/env/files/2025/11/691193b3311953.40139965-172x215.png 172w" style="font-family: inherit; font-style: inherit; font-weight: inherit;" width="819"/></p>
<p> </p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-e747bc35-f34e-48ed-9934-367f34c26ca9"><span class="se-fs-fs19 se-ff-nanumsquare" id="SE-02158fe2-447d-4fa8-95d9-6c29b896d45e"><b>소화기는 어떻게 버려야 할까?</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-881e41ce-2332-4c35-aea1-5c95ca2ad995"><span class="se-fs- se-ff-nanumsquare" id="SE-51cf87cf-0547-436f-a7b3-05fb6b7b4f63">유효기간이 지나거나 노후된 소화기는 </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-24a66af9-3f9b-4824-aa23-f751daf6caf8"><span class="se-fs- se-ff-nanumsquare" id="SE-bc72474e-5735-4cda-8e8f-4c1f9b86f6d3"><b>대형폐기물처럼 신고 필증을 부착해 배출</b></span><span class="se-fs- se-ff-nanumsquare" id="SE-227dbde2-bcc8-4cbe-9ff0-a5c2691e256b">해요. </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-47818294-090c-40b5-b5c4-4b26e199b4d4"><span class="se-fs- se-ff-nanumsquare" id="SE-b819eb8e-ef76-4bd0-887f-ede79731d215">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-985dac79-6ebd-40a5-b006-6443acf7062f"><span class="se-fs-fs16 se-ff-nanumsquare" id="SE-67caef45-0615-4e89-a5d4-880bea1c1dcb"><b>✔️오프라인에서는?</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-cd95ca9b-b995-4f0c-a475-9bfee96d4a96"><span class="se-fs- se-ff-nanumsquare" id="SE-648ebf73-7811-472a-8093-245a94656912">가까운 동 주민센터를 방문하여 소화기 폐기물 필증을 발급해요. </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-2603731a-efae-4183-a038-64de32d2c522"><span class="se-fs- se-ff-nanumsquare" id="SE-8da87000-d93f-4527-af38-dabe51a34aaa">폐소화기에 필증을 부착한 후 폐기물 배출장소에 직접 배출해요.</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-1e130f12-3595-4fb7-bb0d-60ce069570f7"><span class="se-fs- se-ff-nanumsquare" id="SE-3385e6f6-3fde-43f2-8eec-8cf79727b310">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-88531063-f416-4fe3-91ed-9621e6768367"><span class="se-fs-fs16 se-ff-nanumsquare" id="SE-3b73407d-8a09-4365-9efd-3d9ab4f3f62b"><b>✔️온라인에서는?</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-12a0dd04-190e-4697-8d5d-4b8bc11f5dcd"><span class="se-fs- se-ff-nanumsquare" id="SE-10fe368d-4c05-4323-a4bc-65316ec110dc">거주하는 자지추 홈페이지에 접속해 </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-fb5590e7-928d-4fc7-8117-4f85ae784d22"><span class="se-fs- se-ff-nanumsquare" id="SE-f628895f-8ed9-40d3-b373-50d9a6025dae">대형폐기물 신청 후 신고필증을 출력하거나 직접 메모해요.</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-e6886496-a8b6-458d-8a63-75de49a54ec5"><span class="se-fs- se-ff-nanumsquare" id="SE-c1ebb343-7805-4a84-919f-751b897b4127">폐소화기에 필증을 부착한 후 수거 신청한 장소에 직접 배출해요. </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-0e82328e-87b2-4276-a7fb-e20ee5f58797"><span class="se-fs- se-ff-nanumsquare" id="SE-dc24a9cc-c619-4434-b2af-4b20e7c40083">​</span></p>
<p> </p>
<p><span style="font-size: 12px;"></span><img alt="251107_기후환경본부_에코의 모든 것_폐소화기 처리 방법_시안_v1_04" class="alignnone size-large wp-image-565252" decoding="async" height="1024" loading="lazy" sizes="(max-width: 819px) 100vw, 819px" src="//news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-819x1024.png" srcset="https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-819x1024.png 819w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-240x300.png 240w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-160x200.png 160w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-768x960.png 768w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-1229x1536.png 1229w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-1638x2048.png 1638w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-62x78.png 62w, https://news.seoul.go.kr/env/files/2025/11/691193bb88ddd7.86186561-172x215.png 172w" style="font-family: inherit; font-style: inherit; font-weight: inherit;" width="819"/></p>
<p> </p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-ed0889b4-ecff-4051-a369-5f4e1fae0b53"><span class="se-fs-fs19 se-ff-nanumsquare" id="SE-910cd88c-e0ad-44cd-9709-8114fac2f354"><b>🧯11월 9일은 소방의 날🧯</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-d10ed05a-e9ab-49ab-af5c-42acab9b4f19"><span class="se-fs- se-ff-nanumsquare" id="SE-2699151a-186f-4fa4-abd1-85cfa9863210">소방의 날을 맞아 올바른 소화기 사용법을 다시 한번 살펴볼까요? </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-8b85e149-9abd-43a7-ace2-1781d5bc540d"><span class="se-fs- se-ff-nanumsquare" id="SE-eaf6cfb7-5a43-4276-ace3-93e2affef973">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-e8b64724-7478-4efe-8fbf-42703e9f1460"><span class="se-fs-fs16 se-ff-nanumsquare" id="SE-2c398f81-a3da-47f2-993a-a20ea9fc41e3"><b>✨올바른 소화기 사용법✨</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-980697b8-ebdd-49cb-978b-0cb6d76e4a40"><span class="se-fs- se-ff-nanumsquare" id="SE-bae2d0c6-eaa4-41f0-81d4-74ba48848626"><b>1️⃣안전핀을 뽑는다!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-7e068bb9-e092-4a67-b638-605580cc5f51"><span class="se-fs- se-ff-nanumsquare" id="SE-72e59712-bcbd-4467-a66a-a66ecaecb288"><b>2️⃣호스를 불쪽으로 향한다!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-6990f835-0e03-4b77-8404-bb5fb3163d6d"><span class="se-fs- se-ff-nanumsquare" id="SE-d5ec1bbf-96eb-463d-a3ae-cffb95d6b2cb"><b>3️⃣손잡이를 움켜 잡아 불을 끈다!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-05f425f0-da66-4eef-a337-fd3a72140815"><span class="se-fs- se-ff-nanumsquare" id="SE-4633faa3-cca7-41ab-871a-15b3cfe50c02">​</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-02f4d306-3b7a-4a00-b053-323b6a9cf977"><span class="se-fs- se-ff-nanumsquare" id="SE-5e80c63e-1919-45f0-8d78-bcd2d8f94cd3">소화기 1대는 소방차 1대와 같은 역할을 할 정도로 </span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-8ab153bd-179a-4822-bd27-dac014257859"><span class="se-fs- se-ff-nanumsquare" id="SE-0337cd7d-7534-4fec-895e-59e5e795db78">초기 화재 대응에 중요한 도구예요!</span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-78ab2267-5864-49b5-9981-b82be947926f"><span class="se-fs- se-ff-nanumsquare" id="SE-4631a7da-824f-45fe-ad40-00e3904f3cbe"><b>화재 발생 시 신속하게 대응할 수 있도록 미리미리 체크하세요!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-fe40a936-dcb5-4965-97e3-e1826da2686f"><span class="se-fs- se-ff-nanumsquare" id="SE-937d8b0c-dc25-4dec-879c-0fef928d722e">​</span></p>
<p> </p>
<p><span style="font-size: 12px;"></span><img alt="251107_기후환경본부_에코의 모든 것_폐소화기 처리 방법_시안_v1_05" class="alignnone size-large wp-image-565253" decoding="async" height="1024" loading="lazy" sizes="(max-width: 819px) 100vw, 819px" src="//news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-819x1024.png" srcset="https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-819x1024.png 819w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-240x300.png 240w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-160x200.png 160w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-768x960.png 768w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-1229x1536.png 1229w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-1638x2048.png 1638w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-62x78.png 62w, https://news.seoul.go.kr/env/files/2025/11/691193c402cf66.02063068-172x215.png 172w" style="font-family: inherit; font-style: inherit; font-weight: inherit;" width="819"/><span style="font-size: 12px;"> </span><span style="font-size: 12px;"> </span></p>
<p> </p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-02eb53e6-223e-41e5-b29a-3ae39dcd6dc6"><span class="se-fs-fs16 se-ff-nanumsquare" id="SE-1af0ae78-51e9-48b7-9ae5-76a41cb5ec78"><b>11월 9일은 소방의 날!</b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-ce863341-f5c2-4b88-b406-87e4f053ab57"><span class="se-fs- se-ff-nanumsquare" id="SE-f669f71f-c496-4990-b3d2-3d861317a68f"><b>여러분의 안전을 위한 소화기, </b></span></p>
<p class="se-text-paragraph se-text-paragraph-align-center" id="SE-27cfb797-8206-4f76-8a97-29c7a87bff11"><span class="se-fs- se-ff-nanumsquare" id="SE-bfd16541-15f8-4e85-aea9-83a5d3a610d4"><b>지금 바로 점검해 보세요!</b></span></p>
<p> </p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="소화기의 유효기간은 제조 연월로부터 10년으로, 유효기간이 지난 분말 소화기는 폐기해야 해요. 유효기간이 지나지 않았더라도 1️⃣호스, 안전핀 등 외관의 부식이 심하거나 2️⃣압력계 바늘이 ''빨간색, 노란색'' 영역에 있으면 폐기해야 한답니다.
어떻게 버려야 하는지 카드뉴스를 통해 확인해 보세요!" data-img="https://news.seoul.go.kr/env/files/2025/11/20251110_163049.png" data-title="소화기에도 유효기간이 있다? 폐소화기 버리는 방법" data-url="https://news.seoul.go.kr/env/?p=565249" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565249&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565249")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565249")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565249&amp;title=%EC%86%8C%ED%99%94%EA%B8%B0%EC%97%90%EB%8F%84+%EC%9C%A0%ED%9A%A8%EA%B8%B0%EA%B0%84%EC%9D%B4+%EC%9E%88%EB%8B%A4%3F+%ED%8F%90%EC%86%8C%ED%99%94%EA%B8%B0+%EB%B2%84%EB%A6%AC%EB%8A%94+%EB%B0%A9%EB%B2%95")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/env/?p=565249"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="565249"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/env/archives/565249"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/env/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/env/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="25"/>
<input name="post_id" type="hidden" value="565249"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-sapgreen" href="https://news.seoul.go.kr/env/archives/category/climate-environment-news_c1/climate-environment-news-n1?queryString" title="기후환경 소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '11월 9일은 소방의 날! 소화기에도 유효기간이 있다고? ​ 소화기의 유효기간은 10년? 소화기의 유효기간은 제조 연월로부터 10년으로, ''소방시설 설치 및 관리에 관한 법률'' 에 따라 10년이 지난 분말 소화기는 폐기해야 해요. ​ 단, 한국소방산업기술원으로부터 성능 확인을 받은 경우 1회에 한하여 3년을 연장하여 사용 할 수 있어요. ​ 유효기간이 지나', '1100000000', 'https://news.seoul.go.kr/env/files/2025/11/691193cc3cfd97.74408244-819x1024.png', '2025-11-10 16:31:25+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/welfare/archives/574835', '(새소식2025-98)(#인천)''인천검단신도시 AB13블록 호반써밋 3차'' 서울시 장애인 기관추천 특별공급 ...', '43a3c7f720e715e0b72e10df6d6569e8', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<p><span style="color: #0000ff;"><strong>필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). </strong></span><strong>단, 예비추천자는 재추천 제한기간의 적용을 받지 않음.</strong></p>
<p><strong>※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 <span style="background-color: #ffff99;">무주택으로 인정 요청하는 경우</span></strong><span style="color: #0000ff;">[<a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">(클릭)</a><a href="https://news.seoul.go.kr/welfare/archives/563722" style="color: #0000ff;">「주택공급에 관한 규칙」 제53조(주택소유 여부 판정기준) 증빙자료 안내 &lt; 복지 &lt; 서울특별시 (seoul.go.kr)]</a></span><strong> 따라 반드시 증빙자료 제출</strong></p>
<p>※ 세대구성원 전원의 최근 10년간 지방세 세목별 과세증명서<strong>(재산세 주택분)</strong>를 구비하여야 함(용도 : 무주택세대 구성원 기간 확인용)</p>
<p><strong>※ 기관추천 절차</strong></p>
<table>
<tbody>
<tr>
<td colspan="3">
<p><b>인천검단신도시 </b><b>AB13</b><b>블록 호반써밋 </b><b>3</b><b>차</b></p>
</td>
</tr>
<tr>
<td>
<p><b>절차</b></p>
</td>
<td>
<p><b>일정</b></p>
</td>
<td>
<p><b>참고사항</b></p>
</td>
</tr>
<tr>
<td>
<p>1.주소지관할</p>
<p>동주민센터</p>
<p>방문 신청</p>
</td>
<td>
<p><b>11.13.(</b><b>목</b><b>)-11.17.(</b><b>월</b><b>)</b></p>
<p><b>15:00</b>까지</p>
<p>(주민센터 접수기준)</p>
</td>
<td>
<p>신청자격 : 서울시 등록 만 19세 이상 장애인으로 입주자모집공고일 현재 무주택 세대구성원이며, 서울시에 3개월 이상 계속 거주하고 있는 자</p>
</td>
</tr>
<tr>
<td>
<p>2. 입주자모집공고</p>
</td>
<td>
<p><b>11.21.(</b><b>금</b><b>) </b>예정</p>
</td>
<td>
<p>분양 주택 홈페이지 및 청약홈에서 확인 가능</p>
</td>
</tr>
<tr>
<td>
<p>3. 기관추천</p>
<p>포기서약서 제출</p>
</td>
<td>
<p><b>11.24.(</b><b>월</b><b>) 16:00</b>까지</p>
</td>
<td>
<p><u>주민센터 방문 혹은 </u><u>Fax </u><u>제출</u> (Fax : 02-768-8875)</p>
<p>[<b>발송 후 장애인자립지원과</b><b>(02-2133-9611)</b><b>로 유선 연락 필수</b>]</p>
<p>※입주자 모집공고 확인 후 신청의사 없어진 경우 제출</p>
</td>
</tr>
<tr>
<td>
<p>4. 추천자명단공고</p>
</td>
<td>
<p><b>11.26.(</b><b>수</b><b>) 16:00</b></p>
</td>
<td>
<p>추천자 개별통지 및 복지포털 홈페이지 게시</p>
<p>※서울복지포털 홈페이지 : http://wis.seoul.go.kr</p>
</td>
</tr>
<tr>
<td>
<p>5. 인터넷청약접수</p>
</td>
<td>
<p><b>12.1.(</b><b>월</b><b>) </b>예정</p>
</td>
<td>
<p>청약홈 홈페이지를 통한 인터넷 청약(공인인증서 필요)</p>
</td>
</tr>
<tr>
<td>
<p>6. 당첨자 발표일</p>
</td>
<td>
<p><b>12.9.(</b><b>화</b><b>) </b>예정</p>
</td>
<td>
<p>청약홈 홈페이지 통한 발표 (문의: 1644-7445)</p>
</td>
</tr>
</tbody>
</table>
<p><span><strong>•특별공급 기관추천 신청 자격</strong> : 1. 신청인(장애</span><span>인 본인)이 만 19세 이상 성년</span></p>
<p><span>                                      2. 신청인(장애인 본인)이 서울시에 3개월 이상 계속하여 거주하고 있는 자 </span></p>
<p><span>                                      3. 입주자모집공고일 현재 세대구성원 모두 무주택(주택공급에 관한 규칙 제2조4항, 제4조 5항, </span><span>제35조) 위 3가지 조건을 모두 충족한 자</span></p>
<p><strong>•특별공급 기관추천 선정 기준</strong> : 우선순위 배점기준표(첨부파일 붙임1 참고)에 의거하여 고득점자를 선정</p>
<p><strong>•구비서류</strong></p>
<table>
<tbody>
<tr>
<td> </td>
<td>구비서류</td>
</tr>
<tr>
<td style="text-align: left;">전체 신청자 구비서류</td>
<td style="text-align: left;">
<p>1. 첨부파일 붙임1 특별공급신청서류[특별공급 신청서, 장애인 특별공급 우선순위 배점기준표, 개인정보 동의서, 무주택서약서]</p>
<p>2. 주민등록표등본</p>
<p>3. 주민등록표초본</p>
<p>4. 가족관계증명서</p>
<p>5. 세대구성원 전원의 지방세 세목별 과세증명서[‘전국’단위/재산세(주택) 항목/최근10년치로 조회]</p>
<p>  ※주민센터에서 발급 가능, 위임하여 발급할 경우 <span style="font-size: 12px;">''위임장'' 및 ''위임한 자의 신분증과 도장'' 지참</span></p>
</td>
</tr>
<tr>
<td>해당자 구비서류</td>
<td>
<p style="text-align: left;">1. 첨부파일 붙임1 특별공급신청서류 中 위임장(배우자, 직계존비속에게 위임할 경우 필수 제출)</p>
<p style="text-align: left;">2. 등기사항증명서</p>
<p style="text-align: left;">    [<strong>지방세(주택분 재산세 항목) 납부자의 경우 필수 제출</strong>. 주택을 여러 번 매각한 경우 마지막에 매각한 주택에 대해서만 제출.]</p>
<p>    [주민센터 무인민원 발급기 통해 발급 가능한지 해당 주민센터 확인, 대법원인터넷등기소(http://www.iros.go.kr) 통한 온라인 발급 가능]</p>
</td>
</tr>
<tr>
<td style="text-align: left;"><strong>신청 포기자 구비서류</strong></td>
<td>
<p style="text-align: left;">1.<span> <strong>기관추천 포기 서약서 [<b>11.24.(</b><b>월</b><b>) 16:00</b>까지 </strong></span><span><strong>주민센터 제출 또는 Fax제출]</strong><br/></span><span>* <strong>팩스번호 : 02-768-8875 </strong> 발송 시 <strong>장애인자립지원과 유선 연락 필수(02-2133-7462)</strong></span></p>
</td>
</tr>
</tbody>
</table>
<p> </p>
<p><b><strong>※</strong> </b><b>특별공급 개요</b></p>
<p>- 특별공급 대상 : 인천검단신도시 AB13블록 호반써밋 3차(인천광역시 서구 원당동 1063-2일원)</p>
<p>- 특별공급 세대 : 4세대 (서울시 고득점자 추천, 장애인 특별공급 배점 확인)</p>
<table>
<tbody>
<tr>
<td colspan="2">
<p><b>타입</b></p>
</td>
<td>
<p><b>84A</b></p>
</td>
<td>
<p><b>84B</b></p>
</td>
<td>
<p><b>84C</b></p>
</td>
<td>
<p><b>84D</b></p>
</td>
<td>
<p><b>합계</b></p>
</td>
</tr>
<tr>
<td rowspan="2">
<p><b>추천</b></p>
</td>
<td>
<p><b>확정</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>1</b></p>
</td>
<td>
<p><b>4</b></p>
</td>
</tr>
<tr>
<td>
<p><b>예비</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>5</b></p>
</td>
<td>
<p><b>20</b></p>
</td>
</tr>
</tbody>
</table>
<p>- 분양문의 :<strong><span style="background-color: #ffff00; color: #0000ff;"> 1670-1331</span></strong></p>
<p> </p>
<p class="HStyle0"><strong><span style="line-height: 160%; letter-spacing: -0.05em; font-family: ''맑은 고딕''; font-size: 12pt; position: relative;">• 관련 문의 </span></strong></p>
<p><strong><span>   ※ 분양문의:<span style="background-color: #ffff00; color: #0000ff;"> 1670-1331</span></span></strong><strong style="font-size: 12px;">(분양가격, 공급 일정, 계약금 등의 납부시기, 입주자에 대한 융자지원 내용 등 모든 주택 관련 문의)</strong></p>
<p><strong><span>   ※ 청약 관련 문의 : 청약홈 콜센터(1644-7445) (기관추천 이후 청약 절차에 관한 모든 문의)</span></strong><span></span></p>
<p><span><strong>   ※ 기관추천 관련 문의 : 다산콜센터(02-120), </strong></span><span><strong>서울시청 상담지원관(02-2133-7462)</strong></span></p>
<p> </p>
<div>
<p><span><strong><em>※신청 시 유의사항 안내</em></strong></span></p>
<p><span>○ 7월부터 시행되는 ''장애인 특별공급 위임장 작성 가능 조건 및 무주택 기간 산정 변경 안내''를 확인부탁드립니다.</span></p>
<p><span>○ 장애인 특별공급 주의사항</span></p>
<p>당첨자 발표 이후라도 주택소유 여부, 수도권 거주요건, 재당첨 제한 등의 신청자격에대하여 확인한 결과 부적격자(공급대상에서 제외되는 자)로 판명되거나 당첨자 서류 제출일에 당첨자 서류를 제출하지 아니할 경우에는 불이익(계약체결 불가, 일정기간 입주자저축 사용 및 입주자선정 제한 등)을 받으니 반드시 입주자모집공고문의 신청 자격, 기준, 일정, 방법, 유의사항 등을 정확히 확인 후 신청하시기 바랍니다.(상세사항 붙임 안내문 참고 혹은<strong><span style="background-color: #ffff00; color: #0000ff;"> 1670-1331</span></strong><span style="font-size: 12px;">전화 문의)</span></p>
<p><span>○ 최근 속칭 브로커(분양권 불법 명의대여 알선)에게 속아 일정 금액을 받고 분양권 명의를 대여해주는 사례가 있습니다.</span></p>
<p><span>     브로커는 물론 명의를 대여해주신 분들께서도 「주택법」 위반으로 처벌받을 수 있으니 주의하시기 바랍니다.</span></p>
<p><span>     불법 명의대여로 추천받은 사례가 발견되는 경우, 수사기관에 고발대상이 되며, 기관추천 기회가 박탈됨을 알려드립니다.</span></p>
<p><span>     불법 명의대여 신고 : <strong>서울시 장애인자립지원과 또는 서울시 민생사법경찰단(02-2133-8883)</strong></span></p>
</div>
<div>
<p><span>○ 기초수급, 차상위계층, 장애인연금 대상자는 분양권 계약 시, 정부 보조금이 중지될 수 있으니 이 점 고려하시어 신청해주시기 </span><span>바랍니다.</span></p>
<p>○ <strong><span style="background-color: #ffffff;">예비자 추첨방식 :</span></strong>기관추천 특별공급 당첨 대상자(확정자)가 청약 신청일에 신청을 하지 않은 경우와 특정유형의 특별공급에서 미달이 발생한 경우에 해당 물량은 <span style="text-decoration: underline;">기관추천 예비자와 전체 특별공급 신청자 중 낙첨자를 대상</span>으로 추첨의 방법으로 선정하게 됩니다.(관련 상세문의:<strong><span style="background-color: #ffff00; color: #0000ff;">1644-7445</span></strong>)</p>
<p><span>○ 임대주택 거주자는 분양권 계약 시 「주택공급에 관한 규칙」 개정(분양권은 주택소유자로 간주)으로 임대주택 거주자격이 박탈될 수 </span><span>있습니다.</span></p>
<p>○ 장애인 특별공급 기관추천은 ⌈주택공급에 관한 규칙⌋ 및 주관부처 유권해석에 따라 자격 요건을 판단합니다. 따라서 이에 해당하지 않는 것으로 판별될 경우 신청이 반려되거나 직권으로 정정될 수 있으니 이점 유의하시기 바랍니다.(주택공급에관한규칙 관련 문의:1599-0001)</p>
<p><span>○ 서울시 장애인 특별공급은 &lt;서울복지포털&gt; 홈페이지 공지를 통해 정확한 일정이 공고됩니다. </span></p>
<p><span>     <strong>특별공급 문자알리미 서비스는 통신상의 오류 등으로 발송되지 않더라도 법적인 효력이 없으니, </strong></span><strong>홈페이지를 통해 공지를 수시로 확인하여 주시기 바랍니다.</strong></p>
<p>붙임1.  <a href="//news.seoul.go.kr/welfare/files/2025/07/688821c986dcb0.64140675.zip" rel="noopener" target="_blank">특별공급 신청서류 및 배점기준표(2025)</a></p></div>
<p>붙임2. <a href="//news.seoul.go.kr/welfare/files/2025/11/6912825e98dfc4.66485323.pdf" rel="noopener" target="_blank"> 호반써밋 인천검단Ⅲ_기관추천 특별공급 안내문</a><a href="//news.seoul.go.kr/welfare/files/2025/08/68947eceb2d229.32831662.pdf" rel="noopener" target="_blank"></a></p>
<p>붙임3.  <a href="//news.seoul.go.kr/welfare/files/2025/06/6861e1bf6df0f6.13148985.hwpx" rel="noopener" target="_blank">구비서류 검토 및 우선순위 배점기준표 작성 유의사항</a></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="(새소식2025-98)(#인천)''인천검단신도시 AB13블록 호반써밋 3차'' 서울시 장애인 기관추천 특별공급" data-img="" data-title="(새소식2025-98)(#인천)''인천검단신도시 AB13블록 호반써밋 3차'' 서울시 장애인 기관추천 특별공급 안내" data-url="https://news.seoul.go.kr/welfare/?p=574835" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574835&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574835")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574835")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fwelfare%2F%3Fp%3D574835&amp;title=%28%EC%83%88%EC%86%8C%EC%8B%9D2025-98%29%28%23%EC%9D%B8%EC%B2%9C%29%27%EC%9D%B8%EC%B2%9C%EA%B2%80%EB%8B%A8%EC%8B%A0%EB%8F%84%EC%8B%9C+AB13%EB%B8%94%EB%A1%9D+%ED%98%B8%EB%B0%98%EC%8D%A8%EB%B0%8B+3%EC%B0%A8%27+%EC%84%9C%EC%9A%B8%EC%8B%9C+%EC%9E%A5%EC%95%A0%EC%9D%B8+%EA%B8%B0%EA%B4%80%EC%B6%94%EC%B2%9C+%ED%8A%B9%EB%B3%84%EA%B3%B5%EA%B8%89+%EC%95%88%EB%82%B4")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/welfare/?p=574835"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="574835"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/welfare/archives/574835"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/welfare/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="27"/>
<input name="post_id" type="hidden" value="574835"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-orange" href="https://news.seoul.go.kr/welfare/archives/category/handicap-news_c1/news_handicap-news-n1?queryString" title="장애인복지소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '필독: 재추천 제한기간(6개월)= 서울시의 추천을 받은 자(공공/임대 포함)는 청약신청을 하지 않더라도 ''서울시 추천명단 공고일''로부터 6개월간 재추천이 제한됨(확정자는 재추천제한기간동안 장애인 특별공급 신청 불가, 기관추천 불가). 단, 예비추천자는 재추천 제한기간의 적용을 받지 않음. ※ 주택을 소유하였으나「주택공급에 관한 규칙」 제53조에 해당하여 무', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/plugins/seoul-ccl/images/img_opentype04.png', '2025-11-11 09:26:22+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353479&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025지역주택조합 실태조사 결과', 'b8f3447f5a63a2472b2b20a75c178c8b', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">2025년 지역주택조합 실태조사 결과를 붙임과 같이 안내해 드리니 참고바랍니다.</div></td></body></html>', '2025년 지역주택조합 실태조사 결과를 붙임과 같이 안내해 드리니 참고바랍니다.', '1120000000', NULL, '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id IN (SELECT id FROM source_sites WHERE name IN ('서울특별시청', '서울시청')) AND category = 'NOTICE' AND is_active = true LIMIT 1), 'https://news.seoul.go.kr/env/archives/565246', '2026 서울국제정원박람회, 서울다움 담은 작가정원 국제 공모', '3afd4c56bcdad123a0b91a4c8deea9e3', '<html><body><div id="post_content">
<!-- wp본문시작 -->
<div class="hwp-wrap">
<p class="hwp-sub">- ‘2026 서울국제정원박람회’ 대표할 작가정원 5개소 국제공모 …12.5.~12.8. 접수</p>
<p class="hwp-sub">- 국내외 전문가 대상 정원작품 모집…서울숲 일대 존치정원으로 지속가능성 강조</p>
<p class="hwp-sub">- 공모주제 ‘서울류(流)-The Wave of Seoul’로 K문화 선도하는 ‘서울다움’을 정원으로 표현</p>
<p class="hwp-sub">- 2026 박람회는 서울숲 일대에서 26년 5~10월 개최…매헌시민의숲 가을 행사도</p>
<p class="hwp-sub">- K컬처 콘텐츠 기반 스토리가 있는 예술정원…자연과 도시문화 공존하는 정원도시 서울</p>
<p class="hwp-link-show display-none"><a class="hwp-link pc" href="#"><img alt="내 손안에 서울 관련 컨텐츠 보러가기→" decoding="async" src="//news.seoul.go.kr/welfare/wp-content/mobile-themes/seoul/images/ico/icon-link-pc.png"/></a> <a class="hwp-link mo" href="#"><img alt="내 손안에 서울 관련 컨텐츠 보러가기→" decoding="async" src="//news.seoul.go.kr/welfare/wp-content/mobile-themes/seoul/images/ico/icon-link-mo.png"/></a></p>
</div>
<p class="newsTitle"><strong>□ 서울시는 25.12월 8일(월)까지 ‘2026 서울국제정원박람회(이하 2026 정원박람회)’의 작가정원 5개 작품에 대한 국제공모를 진행하고, ‘서울류(流)-The Wave of Seoul’을 주제로 한류를 넘어 ‘서울다움’을 보여줄 정원 작품을 찾는다.</strong></p>
<p class="newsCont">○ 서울국제정원박람회는 서울의 공원·녹지 공간에 수준 높은 정원을 조성해 경관을 재창조하고 하고 정원문화를 확산시키는 ‘정원도시 서울’ 대표 행사다.</p>
<p class="newsTitle"><strong>□ 2026 정원박람회는 26년 5월 1일부터 10월 27일까지(180일간) 서울숲 일대에서 ‘Seoul, Green Culture’를 주제로 펼쳐진다. 시는 2024년 뚝섬한강공원과 2025년 보라매공원에서의 성공적 개최에 이어 서울 도심 속 대표 공원인 서울숲을 배경으로 정원·문화·예술이 어우러진 행사를 선보인다는 계획이다. 10월에는 ‘매헌시민의숲’에서 가을 축제도 동시에 펼쳐진다.</strong></p>
<p class="newsCont">○ 2025년 보라매공원에서 165일간 1,044만 명이 방문하며 서울시 대표 ‘텐밀리언셀러’ 행사로 거듭난 ‘서울국제정원박람회’는 내년에는 ‘천만 명의 도시, 천만 명의 정원, 천만 명의 방문’이라는 의미를 담아 ‘천만의 정원’이라는 새로운 부제를 달고 진행된다.</p>
<p class="newsTitle">□ 서울숲은 한강과 성수, 왕십리 일대를 잇는 서울의 대표적 생태축으로, 도시와 자연, 사람과 예술이 공존하는 공간이다. 시는 이번 정원박람회를 통해 서울숲뿐 아니라 한강·응봉산·중랑천·뚝섬 일대를 연계한 ‘가든 커넥터 네트워크’를 조성해 ‘서울형 정원문화의 중심지’로 재조명할 계획이다.</p>
<p class="newsTitle"><strong>□ 이번 국제공모의 주제는 ‘서울류(流)-The Wave of Seoul’로 개소당 250㎡ 내외 면적의 5개 작품을 모집한다. ‘서울의 흐름’을 의미하는 ‘서울류’는 한류를 넘어 ‘서울다움’에 집중한 주제다. 시는 서울이라는 도시가 만들어내는 문화적 힘과 콘텐츠를 정원으로 해석한, 창의적이고 수준 높은 작품들이 제시되길 기대한다고 밝혔다.</strong></p>
<p class="newsTitle">□ 시는 이번 작가정원 작품은 주변 환경과 어울리는 창의적이고 예술적인 ‘식재’ 위주의 자연주의 정원을 권장하며 과도한 조형적 시설물 설치는 지양한다고 강조했다. 또한 참가자는 작품 조성 이후에도 행사 기간 동안 정원의 유지관리에 참여해야 한다고 밝혔다. 이를 통해 계절 변화에 따라 다양한 아름다움을 보여주고 오랜 기간 지속가능한 정원을 선보인다는 계획이다.</p>
<p class="newsTitle">□ 심사는 1차 서류 심사로 10팀을 선발한 후 2차 PT 심사를 통해 최종 5팀을 선정할 계획이다. 선정된 작품은 2026년 봄 서울숲 내 주요 대상지에 개소당 약 250㎡ 규모로 조성될 예정이다. 조성 후에는 내년 4월 3차 현장심사를 통해 금상·은상·동상을 선정해 2026 정원박람회 개막식 당일 시상할 예정이다.</p>
<p class="newsCont">○ 작가정원은 개소당 7천만원의 지원금을 받아 조성되며, 시상금은 금상(1팀)에 1천만원, 은상(2팀)에 6백만원, 동상(2팀)에 3백만원이 수여된다.</p>
<p class="newsTitle">□ ‘2026 서울국제정원박람회 작가정원 국제공모’ 작품 접수는 25.12월 5일(금)부터 12월 8일(월) 16시(한국시각·GMT+9)까지 진행된다. 공모에 대한 자세한 사항은 서울시 누리집(고시·공고) 및 서울국제정원박람회 누리집(<a href="//festival.seoul.go.kr/garden" rel="noopener" target="_blank">festival.seoul.go.kr/garden</a>) 등에서 확인할 수 있다.</p>
<p class="newsTitle">□ 시는 이번 공모를 통해 서울숲을 중심으로 ‘정원도시 서울’의 문화적 확장을 이어간다. 2024년 뚝섬의 ‘시민대정원’, 2025년 보라매공원의 ‘텐밀리언셀러’에 이어, 2026년 서울숲에서는 도심 속에서 자연과 문화가 교차하는 새로운 ‘정원문화의 물결’을 제시하겠다는 의지다.</p>
<p class="newsTitle"><strong>□ 이수연 서울시 정원도시국장은 “2026 서울국제정원박람회는 서울숲의 풍부한 자연 생태적 맥락 위에 ‘K-컬처 콘텐츠와 결합한 스토리가 있는 예술정원’으로 조성할 예정”이라며 “서울의 정원은 단순히 식물을 심는 공간이 아니라 아름다움에 문화와 스토리를 더한 공간으로, 이를 통해 ‘서울국제정원박람회-천만의 정원’을 명실상부한 글로벌 정원문화 축제로 만들겠다”라고 밝혔다.</strong></p>
<!-- wp본문끝 -->
<!-- 마일리지 이벤트 -->
<!-- <div style="margin-bottom:-20px">
	<img src="/wp-content/themes/seoul/images/sns_event.jpg" alt="마일리지 적립 이벤트가 2014년 3월부로 종료됩니다." />
</div> -->
<!-- //마일리지 이벤트 -->
<div class="" id="sns_elem" style="display:block;">
<div class="snsWrap">
<ul class="snsUL"><li style="list-style-type:none !important"><div id="posting_target_div"></div><span class="frist" onclick="scrap(9);return false;" style="list-style-type:none !important;"><a href="#" title="좋아요"><em class="invisible">추천하기</em><span>0</span></a></span></li>
<li style="list-style-type:none !important">
<div class="scrap_print"><a href="#print" onclick="scrap(11);return false;" title="새창열림"><span>인쇄</span></a></div>
<div class="scrap_slt"><a class="scrap-btm" href="#sns_elem_dropdownmenu" onclick="javascript:show_drop_box()">스크랩<span> </span></a></div></li>
</ul>
<div class="scrap_select_new" id="sns_elem_dropdownmenu">
<ul>
<li data-description="서울시는 오는 12월 8일(월)까지 ‘2026 서울국제정원박람회(이하 2026 정원박람회)’의 작가정원 5개 작품에 대한 국제공모를 진행하고, ‘서울류(流)-The Wave of Seoul’을 주제로 한류를 넘어 ‘서울다움’을 보여줄 정원 작품을 찾는다." data-img="" data-title="2026 서울국제정원박람회, 서울다움 담은 작가정원 국제 공모" data-url="https://news.seoul.go.kr/env/?p=565246" id="kakao-link-btn-2" onclick="scrap(12)">
<a href="#kakaotalk" title="새창열림">
<span class="ico-set-kakao"></span><span class="txt-sns">카카오톡</span>
</a>
</li>
<li onclick=''scrap(1,"https://www.facebook.com/dialog/share?app_id=640363331927944&amp;href=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565246&amp;redirect_uri=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565246")''>
<a href="#facebook" title="새창열림">
<span class="ico-set-facebook"></span><span class="txt-sns">페이스북</span>
</a>
</li>
<li onclick=''scrap(0,"https://twitter.com/share?url=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565246")''>
<a href="#twitter" title="새창열림">
<span class="ico-set-twitter"></span><span class="txt-sns">X</span>
</a>
</li>
<li onclick=''scrap(5,"https://share.naver.com/web/shareView.nhn?url=https%3A%2F%2Fnews.seoul.go.kr%2Fenv%2F%3Fp%3D565246&amp;title=2026+%EC%84%9C%EC%9A%B8%EA%B5%AD%EC%A0%9C%EC%A0%95%EC%9B%90%EB%B0%95%EB%9E%8C%ED%9A%8C%2C+%EC%84%9C%EC%9A%B8%EB%8B%A4%EC%9B%80+%EB%8B%B4%EC%9D%80+%EC%9E%91%EA%B0%80%EC%A0%95%EC%9B%90+%EA%B5%AD%EC%A0%9C+%EA%B3%B5%EB%AA%A8")''>
<a href="#naverblog" title="새창열림">
<span class="ico-set-blog"></span><span class="txt-sns">네이버블로그</span>
</a>
</li>
<li class="sns_urlcopy">
<input aria-hidden="true" class="invisible sr-only" id="urlcopy_scrap" name="urlcopy" readonly="readonly" tabindex="-1" title="URL 주소" type="text" value="https://news.seoul.go.kr/env/?p=565246"/>
<a class="btn-urlcopy" href="#none" onclick="urlCopy(''urlcopy_scrap'')">
<span class="ico-set-urlcopy"></span><span class="txt-sns">URL 복사</span>
</a>
</li>
</ul>
<button class="scrap-close scrap-close-btm" type="button">닫기</button>
</div>
</div>
</div>
<div class="mail_box">
<div class="mail_box_cont">
<form action="#" class="mail_form" name="mail_form" style="margin-top:5px;">
<input name="ID" type="hidden" value="565246"/>
<input name="IP" type="hidden" value="115.84.166.41"/>
<input name="parent_ID" type="hidden" value="https://news.seoul.go.kr/env/archives/565246"/>
<label for="mailaddress2" style="font-weight:bold;">메일주소</label>
<input id="mailaddress2" name="address" placeholder="예)seoul@seoul.go.kr" style="width:245px;margin-left:5px;border:1px solid #d4d4d4;height:40px;" type="text" value=""/><br/>
<div class="btnbox">
<input class="btncancel" id="mail_cancle" type="button" value="취소"/>
<input class="btnsend" id="mail_sender" type="button" value="전송"/>
</div>
</form>
</div>
</div>
<div class="content_manager_info_2023" id="content_manager_info"><a href="//www.kogl.or.kr/info/licenseType4.do" rel="license" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)"><img alt="제4유형:출처표시+상업적 이용금지+변경금지" src="https://news.seoul.go.kr/env/wp-content/plugins/seoul-ccl/images/img_opentype04.png"/></a><span class="new">본 저작물은 "공공누리" <a href="//www.kogl.or.kr/info/licenseType4.do" target="_blank" title="제4유형 공공누리 유형안내 사이트로 이동(새창)">제4유형:출처표시+상업적 이용금지+변경금지</a> 조건에 따라 이용 할 수 있습니다.</span></div>
<script>var satisfaction_ajaxurl = ''/env/wp-admin/admin-ajax.php''</script>
<script src="/wp-content/plugins/seoul-satisfaction-survey/js/seoul_satisfaction_survey.js"></script>
<div class="sib-viw-board-rating sib-viw-board-rating-new" id="ratingWrapper">
<form id="frmRating" method="post" name="frmRating" onsubmit="return sendSatisfactionSurvey(jQuery(this))">
<input name="blog_id" type="hidden" value="25"/>
<input name="post_id" type="hidden" value="565246"/>
<input name="post_type" type="hidden" value="post"/>
<input name="client_id" type="hidden" value="__CLIENT_ID__"/>
<input name="rating" type="hidden" value="Y"/>
<fieldset>
<legend>페이지 만족도 평가</legend>
<div class="sib-rating-new-title">
<p class="sib-rating-title">이 페이지에서 제공하는 정보에 대하여 만족하십니까?</p>
<div class="sib-rating-btns">
<button class="sib-button-rating yes on" data-at="Y" type="button"><span>네</span></button>
<button class="sib-button-rating no" data-at="N" type="button"><span>아니오</span></button>
<input id="sib-viw-board-rating-item_at" name="stsfdg_at" type="hidden" value="Y"/>
</div>
</div>
<div class="sib-viw-board-rating-content">
<label for="sib-viw-board-rating-item1">
<input id="sib-viw-board-rating-item1" name="score" type="radio" value="5"/> <span class="sib-ico-set-board-rating5"></span><span class="hd-element">5점 - 매우만족</span>
</label>
<label for="sib-viw-board-rating-item2">
<input id="sib-viw-board-rating-item2" name="score" type="radio" value="4"/> <span class="sib-ico-set-board-rating4"></span><span class="hd-element">4점 - 만족</span>
</label>
<label for="sib-viw-board-rating-item3">
<input id="sib-viw-board-rating-item3" name="score" type="radio" value="3"/> <span class="sib-ico-set-board-rating3"></span><span class="hd-element">3점 - 보통</span>
</label>
<label for="sib-viw-board-rating-item4">
<input id="sib-viw-board-rating-item4" name="score" type="radio" value="2"/> <span class="sib-ico-set-board-rating2"></span><span class="hd-element">2점 - 불만족</span>
</label>
<label for="sib-viw-board-rating-item5">
<input id="sib-viw-board-rating-item5" name="score" type="radio" value="1"/> <span class="sib-ico-set-board-rating1"></span><span class="hd-element">1점 - 매우 불만족</span>
</label>
<button class="sib-button sib-lb-color2" id="btnRating" type="submit">평가하기</button>
</div>
</fieldset>
</form>
</div>
<div class="btn-group btn-back-list">
<a class="btn-new-default btn-sapgreen" href="https://news.seoul.go.kr/env/archives/category/planting-trees-news_c1/pnanting-trees-news-n1?queryString" title="조경 소식">목록</a>
</div>
<div class="comment_eungdapso comment_eungdapso_type1">
<p class="txt-1">
		댓글은 자유롭게 의견을 공유하는 공간입니다. 서울시 정책에 대한 신고·제안·건의 등은 <br/><strong>응답소 누리집(전자민원사이트)</strong>을 이용하여 신청해주시기 바랍니다.
	</p>
<p class="txt-2">
		상업성 광고, 저작권 침해, 저속한 표현, 특정인에 대한 비방, 명예훼손, 정치적 목적, 유사한 내용의 반복적 글, 개인정보 유출,그 밖에 공익을 저해하거나 운영 취지에 맞지 않는 댓글은 서울특별시 조례 및 개인정보보호법에 의해 통보없이 삭제될 수 있습니다.
	</p>
<p class="btn"><a href="https://eungdapso.seoul.go.kr/" target="_blank" title="새창열림">응답소 누리집 바로가기</a></p>
</div>
<!-- 서울시 통합배너 위젯 시작 : 문제발생시 해당 영역을 주석처리해 주세요.-->
<div class="" id="ad_area_912_100">
<!-- NHN ACE : [서울시청] 메인_PC 912*100 태그 -->

</div>
<!-- //서울시 통합배너 위젯 종료 -->
</div></body></html>', '- ‘2026 서울국제정원박람회’ 대표할 작가정원 5개소 국제공모 …12.5.~12.8. 접수 - 국내외 전문가 대상 정원작품 모집…서울숲 일대 존치정원으로 지속가능성 강조 - 공모주제 ‘서울류(流)-The Wave of Seoul’로 K문화 선도하는 ‘서울다움’을 정원으로 표현 - 2026 박람회는 서울숲 일대에서 26년 5~10월 개최…매헌시민의숲 가을', '1100000000', 'https://news.seoul.go.kr/welfare/wp-content/mobile-themes/seoul/images/ico/icon-link-pc.png', '2025-11-10 16:23:33+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353444&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025년 성동구 고향사랑기부제 답례품 및 공급업체 선정결과', '09cc2e08de00af7119ede3a160760d04', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">2025년 성동구 고향사랑기부제 답례품 및 공급업체 선정결과를 붙임과 같이 공고합니다.</div></td></body></html>', '2025년 성동구 고향사랑기부제 답례품 및 공급업체 선정결과를 붙임과 같이 공고합니다.', '1120000000', NULL, '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353456&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '성동구체육회와 함께하는 2025 어린이 스키 캠프', '09ed890a41362d3cd3d23a57d82f95bb', '<html><body><td class="p-table__content" colspan="2" title="내용">
<div class="p-photo" data-imagename="2025111013305217798630BCAFACG8318.jpg">
<div class="p-photo__wrap">
<img alt="성동구체육회와 함께하는 2025 어린이 스키 캠프1번째 파일" src="/DATA/bbs/183/2025/11/10/2025111013305217798630BCAFACG8318.jpg" tabindex="0"/>
<span class="p-photo__zoom" tabindex="0">
<a class="p-photo__link" href="/DATA/bbs/183/2025/11/10/2025111013305217798630BCAFACG8318.jpg" title="새창">
<span class="skip">사진 확대보기</span>
<svg fill="rgba(255,255,255,.85)" focusable="false" height="18" width="20">
<use xlink:href="/common/images/program/p-icon.svg#expand-arrows"></use>
</svg>
</a>
</span>
</div>
</div>
<div class="p-photo" data-imagename="2025111013305219132BE47GBBECG7A8E.jpg">
<div class="p-photo__wrap">
<img alt="성동구체육회와 함께하는 2025 어린이 스키 캠프2번째 파일" src="/DATA/bbs/183/2025/11/10/2025111013305219132BE47GBBECG7A8E.jpg" tabindex="0"/>
<span class="p-photo__zoom" tabindex="0">
<a class="p-photo__link" href="/DATA/bbs/183/2025/11/10/2025111013305219132BE47GBBECG7A8E.jpg" title="새창">
<span class="skip">사진 확대보기</span>
<svg fill="rgba(255,255,255,.85)" focusable="false" height="18" width="20">
<use xlink:href="/common/images/program/p-icon.svg#expand-arrows"></use>
</svg>
</a>
</span>
</div>
</div>
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">성동구체육회와 함께하는 2025년 스키캠프를 다음과 같이 홍보하오니, <br/>관심 있는 구민분들께서는 참여하여 주시기 바랍니다.<br/> <br/>※  현재는 응답이 중단된 상태이며,  11월 17일 오전 9시 30분부터 신청이 가능합니다.<br/>      참고 부탁드립니다.</div></td></body></html>', '사진 확대보기 사진 확대보기 성동구체육회와 함께하는 2025년 스키캠프를 다음과 같이 홍보하오니, 관심 있는 구민분들께서는 참여하여 주시기 바랍니다. ※ 현재는 응답이 중단된 상태이며, 11월 17일 오전 9시 30분부터 신청이 가능합니다. 참고 부탁드립니다.', '1120000000', 'https://www.sd.go.kr/DATA/bbs/183/2025/11/10/2025111013305217798630BCAFACG8318.jpg', '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353369&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025년 제14차 건축위원회 개최 알림', 'a714b0de001ccee7d597226b58803a69', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">1. 개최일시: 2025. 11. 11.（화） 14:00<br/> 2. 장    소: 성동구청 5층 세미나실<br/> 3. 안    건: 8건（하왕십리동 879 외 7건）</div></td></body></html>', '1. 개최일시: 2025. 11. 11.（화） 14:00 2. 장 소: 성동구청 5층 세미나실 3. 안 건: 8건（하왕십리동 879 외 7건）', '1120000000', NULL, '2025-11-06 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353384&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025년 MBN 서울마라톤 개최 관련 교통통제 안내（11.16.일）', '0e4fbd543109f9afa61638ab1c5ecb71', '<html><body><td class="p-table__content" colspan="2" title="내용">
<div class="preview_frame">
</div>
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">「2025 MBN 서울마라톤」개최에 따른 우리 구 인근 일부구간 차량통제가 시행될 예정으로,<br/> 대중교통 이용에 참고해 주시기 바랍니다.<br/> <br/>  □ 행사개요<br/>    ○ 대  회  명:「2025 MBN 서울마라톤」<br/>    ○ 통제일시: 2025. 11. 16.（일）06:00~11:30 （구간별 통제안내문 참조）<br/>    ○ 구        간: 광화문광장（출발지）~ 잠실종합운동장（도착지）<br/>       * 통제구간: 동대문구청사거리~신답지하차도~답십리역~장한평역~군자교（08:20~10:30）<br/>    ○ 주    최: MBN, 매일경제</div></td></body></html>', '「2025 MBN 서울마라톤」개최에 따른 우리 구 인근 일부구간 차량통제가 시행될 예정으로, 대중교통 이용에 참고해 주시기 바랍니다. □ 행사개요 ○ 대 회 명:「2025 MBN 서울마라톤」 ○ 통제일시: 2025. 11. 16.（일）06:00~11:30 （구간별 통제안내문 참조） ○ 구 간: 광화문광장（출발지）~ 잠실종합운동장（도착지） * 통제구간: 동대', '1120000000', NULL, '2025-11-06 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353392&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '「내 안전 지키는 안심헬프미」 신청 안내', '80864272a6725ddfc4c664a7bed56b57', '<html><body><td class="p-table__content" colspan="2" title="내용">
<div class="p-photo" data-imagename="20251107151100921GD64F7CF19B9BFDD.jpg">
<div class="p-photo__wrap">
<img alt="「내 안전 지키는 안심헬프미」 신청 안내1번째 파일" src="/DATA/bbs/183/2025/11/07/20251107151100921GD64F7CF19B9BFDD.jpg" tabindex="0"/>
<span class="p-photo__zoom" tabindex="0">
<a class="p-photo__link" href="/DATA/bbs/183/2025/11/07/20251107151100921GD64F7CF19B9BFDD.jpg" title="새창">
<span class="skip">사진 확대보기</span>
<svg fill="rgba(255,255,255,.85)" focusable="false" height="18" width="20">
<use xlink:href="/common/images/program/p-icon.svg#expand-arrows"></use>
</svg>
</a>
</span>
</div>
</div>
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">서울시 「내 안전 지키는 안심헬프미」 지원사업이 실시 중 입니다.<br/> <br/>□ 사업개요<br/>  ○ 지원대상 : 서울 거주 및 서울 소재 직장·학교에 소속된 사람<br/>  ○ 지원내용 : 휴대용 키링 형태의 안심벨 ＇안심헬프미＇<br/>  ○ 신청기간 : 2025. 11. 4.（화） ~ 11. 28.（금） 18:00<br/>  ○ 신청방법 : 서울시 누리집（www.seoul.go.kr/sos） 통하여 개별 온라인 신청, 택배 배송<br/>   - 무료공급 : 여성, 청소년, 노인, 장애인 등 「市 사회안전약자 등 범죄피해예방 지원 조례」에 따른 사회안전약자 중 신청자<br/>   - 일반공급 : 사회안전약자 이외 희망자  ※ 일부 자부담（7천원）<br/>  ○ 주요기능 : 긴급 신고 시 자체 경고음 발생 및 자치구 CCTV 관제센터 신고</div></td></body></html>', '사진 확대보기 서울시 「내 안전 지키는 안심헬프미」 지원사업이 실시 중 입니다. □ 사업개요 ○ 지원대상 : 서울 거주 및 서울 소재 직장·학교에 소속된 사람 ○ 지원내용 : 휴대용 키링 형태의 안심벨 ＇안심헬프미＇ ○ 신청기간 : 2025. 11. 4.（화） ~ 11. 28.（금） 18:00 ○ 신청방법 : 서울시 누리집（www.seoul.go.kr/so', '1120000000', 'https://www.sd.go.kr/DATA/bbs/183/2025/11/07/20251107151100921GD64F7CF19B9BFDD.jpg', '2025-11-07 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353479&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025지역주택조합 실태조사 결과', 'b8f3447f5a63a2472b2b20a75c178c8b', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">2025년 지역주택조합 실태조사 결과를 붙임과 같이 안내해 드리니 참고바랍니다.</div></td></body></html>', '2025년 지역주택조합 실태조사 결과를 붙임과 같이 안내해 드리니 참고바랍니다.', '1120000000', NULL, '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353325&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025년 제24차 건축전문위원회（굴토, 해체） 개최 알림', '08b79b63084c36424d14679cf3e47873', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">심의일시: 2025. 11. 11. （화） 오후 4시 <br/>심의장소: 성동구청 5층 세미나실 <br/>심의안건: 4건（성수동2가 277-7 외3건） <br/>대면심의2건（굴토 2건） 서면심의 2건（해체 2건）</div></td></body></html>', '심의일시: 2025. 11. 11. （화） 오후 4시 심의장소: 성동구청 5층 세미나실 심의안건: 4건（성수동2가 277-7 외3건） 대면심의2건（굴토 2건） 서면심의 2건（해체 2건）', '1120000000', NULL, '2025-11-05 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353468&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2026학년도 성동구 고등학교 입학설명회 영상(유튜브)링크 및 책자 자료 게시', 'a165a189645e9d503ec8b87bbcc9bad3', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">2026학년도 성동구 고등학교 입학설명회 영상 링크와 자료를 다음과 같이 안내해 드립니다 <br/> <br/>* 성동구청 유튜브 https://www.youtube.com/watch?v=U-XsNHd0U7o<br/>  - 1부 특강 및 2부 학교별 설명회<br/>    (※ 설명회 책자는 첨부파일 참고)<br/> <br/>성동구청 교육지원과 ☎ 02-2286-5853</div></td></body></html>', '2026학년도 성동구 고등학교 입학설명회 영상 링크와 자료를 다음과 같이 안내해 드립니다 * 성동구청 유튜브 https://www.youtube.com/watch?v=U-XsNHd0U7o - 1부 특강 및 2부 학교별 설명회 (※ 설명회 책자는 첨부파일 참고) 성동구청 교육지원과 ☎ 02-2286-5853', '1120000000', NULL, '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353362&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2026년 상반기 성동문화재단 전시실 정기대관 모집 공고', 'b7295b03b97630f02b213871816d896d', '<html><body><td class="p-table__content" colspan="2" title="내용">
<div class="p-photo" data-imagename="2025110611142441710A0007E6FD2AE1C.jpg">
<div class="p-photo__wrap">
<img alt="2026년 상반기 성동문화재단 전시실 정기대관 모집 공고3번째 파일" src="/DATA/bbs/183/2025/11/06/2025110611142441710A0007E6FD2AE1C.jpg" tabindex="0"/>
<span class="p-photo__zoom" tabindex="0">
<a class="p-photo__link" href="/DATA/bbs/183/2025/11/06/2025110611142441710A0007E6FD2AE1C.jpg" title="새창">
<span class="skip">사진 확대보기</span>
<svg fill="rgba(255,255,255,.85)" focusable="false" height="18" width="20">
<use xlink:href="/common/images/program/p-icon.svg#expand-arrows"></use>
</svg>
</a>
</span>
</div>
</div>
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">○ 신청방법: 성동문화재단 (sdfac.or.kr) → 문화/축제/전시 → 대관신청 → 전시 대관신청<br/>  - [붙임1] 공고문에 ''대관 제외 기간'' 확인 후 기간 신청</div></td></body></html>', '사진 확대보기 ○ 신청방법: 성동문화재단 (sdfac.or.kr) → 문화/축제/전시 → 대관신청 → 전시 대관신청 - [붙임1] 공고문에 ''대관 제외 기간'' 확인 후 기간 신청', '1120000000', 'https://www.sd.go.kr/DATA/bbs/183/2025/11/06/2025110611142441710A0007E6FD2AE1C.jpg', '2025-11-06 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353444&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025년 성동구 고향사랑기부제 답례품 및 공급업체 선정결과', '09cc2e08de00af7119ede3a160760d04', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">2025년 성동구 고향사랑기부제 답례품 및 공급업체 선정결과를 붙임과 같이 공고합니다.</div></td></body></html>', '2025년 성동구 고향사랑기부제 답례품 및 공급업체 선정결과를 붙임과 같이 공고합니다.', '1120000000', NULL, '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353456&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '성동구체육회와 함께하는 2025 어린이 스키 캠프', '09ed890a41362d3cd3d23a57d82f95bb', '<html><body><td class="p-table__content" colspan="2" title="내용">
<div class="p-photo" data-imagename="2025111013305217798630BCAFACG8318.jpg">
<div class="p-photo__wrap">
<img alt="성동구체육회와 함께하는 2025 어린이 스키 캠프1번째 파일" src="/DATA/bbs/183/2025/11/10/2025111013305217798630BCAFACG8318.jpg" tabindex="0"/>
<span class="p-photo__zoom" tabindex="0">
<a class="p-photo__link" href="/DATA/bbs/183/2025/11/10/2025111013305217798630BCAFACG8318.jpg" title="새창">
<span class="skip">사진 확대보기</span>
<svg fill="rgba(255,255,255,.85)" focusable="false" height="18" width="20">
<use xlink:href="/common/images/program/p-icon.svg#expand-arrows"></use>
</svg>
</a>
</span>
</div>
</div>
<div class="p-photo" data-imagename="2025111013305219132BE47GBBECG7A8E.jpg">
<div class="p-photo__wrap">
<img alt="성동구체육회와 함께하는 2025 어린이 스키 캠프2번째 파일" src="/DATA/bbs/183/2025/11/10/2025111013305219132BE47GBBECG7A8E.jpg" tabindex="0"/>
<span class="p-photo__zoom" tabindex="0">
<a class="p-photo__link" href="/DATA/bbs/183/2025/11/10/2025111013305219132BE47GBBECG7A8E.jpg" title="새창">
<span class="skip">사진 확대보기</span>
<svg fill="rgba(255,255,255,.85)" focusable="false" height="18" width="20">
<use xlink:href="/common/images/program/p-icon.svg#expand-arrows"></use>
</svg>
</a>
</span>
</div>
</div>
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">성동구체육회와 함께하는 2025년 스키캠프를 다음과 같이 홍보하오니, <br/>관심 있는 구민분들께서는 참여하여 주시기 바랍니다.<br/> <br/>※  현재는 응답이 중단된 상태이며,  11월 17일 오전 9시 30분부터 신청이 가능합니다.<br/>      참고 부탁드립니다.</div></td></body></html>', '사진 확대보기 사진 확대보기 성동구체육회와 함께하는 2025년 스키캠프를 다음과 같이 홍보하오니, 관심 있는 구민분들께서는 참여하여 주시기 바랍니다. ※ 현재는 응답이 중단된 상태이며, 11월 17일 오전 9시 30분부터 신청이 가능합니다. 참고 부탁드립니다.', '1120000000', 'https://www.sd.go.kr/DATA/bbs/183/2025/11/10/2025111013305217798630BCAFACG8318.jpg', '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353348&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025년 서울런 신청 안내', '62a055904e95cf1f53da0db77b6fbfad', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">서울형 교육플랫폼  ''서울런（Seoul Learn)'' 은 서울런 학습콘텐츠 이용 수요가 있는 아동·청소년을 폭넓게 지원하오니, 많은 참여 바랍니다.<br/> <br/>＜ 서울런 운영개요 ＞<br/>○ 가입대상: 서울시 거주 만6세~24세이면서 아래 요건 중 하나에 해당하는 자<br/>- 중위소득 60% 이하（수급권자, 차상위계층 포함)<br/>- 법정 한부모가족, 청소년 한부모가족<br/>- 학교밖 청소년<br/>- 다문화가족<br/>- 북한이탈주민 청소년 및 북한이탈주민의 자녀<br/>- 국가보훈대상자（본인·배우자·자녀）<br/>- 가족돌봄청년(중위소득 120% 이하)<br/>- 가족쉼터 보호아동, 관외 거주 市 아동보호시설 보호아동<br/>- 건강장애학생 등<br/>○ 가입방법 : 서울런（https://slearn.seoul.go.kr） 홈페이지에서 신청<br/>○ 지원내용 : 유명 온라인 강의 및 1:1 대학생 멘토링 서비스 무료 제공<br/>○ 문 의 : 고객센터 1533-0909</div></td></body></html>', '서울형 교육플랫폼 ''서울런（Seoul Learn)'' 은 서울런 학습콘텐츠 이용 수요가 있는 아동·청소년을 폭넓게 지원하오니, 많은 참여 바랍니다. ＜ 서울런 운영개요 ＞ ○ 가입대상: 서울시 거주 만6세~24세이면서 아래 요건 중 하나에 해당하는 자 - 중위소득 60% 이하（수급권자, 차상위계층 포함) - 법정 한부모가족, 청소년 한부모가족 - 학교밖 청소', '1120000000', NULL, '2025-11-05 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353392&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '「내 안전 지키는 안심헬프미」 신청 안내', '80864272a6725ddfc4c664a7bed56b57', '<html><body><td class="p-table__content" colspan="2" title="내용">
<div class="p-photo" data-imagename="20251107151100921GD64F7CF19B9BFDD.jpg">
<div class="p-photo__wrap">
<img alt="「내 안전 지키는 안심헬프미」 신청 안내1번째 파일" src="/DATA/bbs/183/2025/11/07/20251107151100921GD64F7CF19B9BFDD.jpg" tabindex="0"/>
<span class="p-photo__zoom" tabindex="0">
<a class="p-photo__link" href="/DATA/bbs/183/2025/11/07/20251107151100921GD64F7CF19B9BFDD.jpg" title="새창">
<span class="skip">사진 확대보기</span>
<svg fill="rgba(255,255,255,.85)" focusable="false" height="18" width="20">
<use xlink:href="/common/images/program/p-icon.svg#expand-arrows"></use>
</svg>
</a>
</span>
</div>
</div>
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">서울시 「내 안전 지키는 안심헬프미」 지원사업이 실시 중 입니다.<br/> <br/>□ 사업개요<br/>  ○ 지원대상 : 서울 거주 및 서울 소재 직장·학교에 소속된 사람<br/>  ○ 지원내용 : 휴대용 키링 형태의 안심벨 ＇안심헬프미＇<br/>  ○ 신청기간 : 2025. 11. 4.（화） ~ 11. 28.（금） 18:00<br/>  ○ 신청방법 : 서울시 누리집（www.seoul.go.kr/sos） 통하여 개별 온라인 신청, 택배 배송<br/>   - 무료공급 : 여성, 청소년, 노인, 장애인 등 「市 사회안전약자 등 범죄피해예방 지원 조례」에 따른 사회안전약자 중 신청자<br/>   - 일반공급 : 사회안전약자 이외 희망자  ※ 일부 자부담（7천원）<br/>  ○ 주요기능 : 긴급 신고 시 자체 경고음 발생 및 자치구 CCTV 관제센터 신고</div></td></body></html>', '사진 확대보기 서울시 「내 안전 지키는 안심헬프미」 지원사업이 실시 중 입니다. □ 사업개요 ○ 지원대상 : 서울 거주 및 서울 소재 직장·학교에 소속된 사람 ○ 지원내용 : 휴대용 키링 형태의 안심벨 ＇안심헬프미＇ ○ 신청기간 : 2025. 11. 4.（화） ~ 11. 28.（금） 18:00 ○ 신청방법 : 서울시 누리집（www.seoul.go.kr/so', '1120000000', 'https://www.sd.go.kr/DATA/bbs/183/2025/11/07/20251107151100921GD64F7CF19B9BFDD.jpg', '2025-11-07 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353369&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025년 제14차 건축위원회 개최 알림', 'a714b0de001ccee7d597226b58803a69', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">1. 개최일시: 2025. 11. 11.（화） 14:00<br/> 2. 장    소: 성동구청 5층 세미나실<br/> 3. 안    건: 8건（하왕십리동 879 외 7건）</div></td></body></html>', '1. 개최일시: 2025. 11. 11.（화） 14:00 2. 장 소: 성동구청 5층 세미나실 3. 안 건: 8건（하왕십리동 879 외 7건）', '1120000000', NULL, '2025-11-06 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353325&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025년 제24차 건축전문위원회（굴토, 해체） 개최 알림', '08b79b63084c36424d14679cf3e47873', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">심의일시: 2025. 11. 11. （화） 오후 4시 <br/>심의장소: 성동구청 5층 세미나실 <br/>심의안건: 4건（성수동2가 277-7 외3건） <br/>대면심의2건（굴토 2건） 서면심의 2건（해체 2건）</div></td></body></html>', '심의일시: 2025. 11. 11. （화） 오후 4시 심의장소: 성동구청 5층 세미나실 심의안건: 4건（성수동2가 277-7 외3건） 대면심의2건（굴토 2건） 서면심의 2건（해체 2건）', '1120000000', NULL, '2025-11-05 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076136/view.do?mid=ID05_040101', '2026 희망온돌 따뜻한 겨울나기 사업 안내', '2004fadb24b990f98357b7a34c1a56b2', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value=" "/>
<div style="text-align: center;"><img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/11/11/71ff6448-5143-43d9-a55a-84764cde8f43.jpg" style="width: 1000px; height: 1415px;"/></div>
</div></body></html>', '2026 희망온돌 따뜻한 겨울나기 사업 안내', '1168000000', 'https://www.gangnam.go.kr/upload/editor/2025/11/11/71ff6448-5143-43d9-a55a-84764cde8f43.jpg', '2025-11-11 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353362&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2026년 상반기 성동문화재단 전시실 정기대관 모집 공고', 'b7295b03b97630f02b213871816d896d', '<html><body><td class="p-table__content" colspan="2" title="내용">
<div class="p-photo" data-imagename="2025110611142441710A0007E6FD2AE1C.jpg">
<div class="p-photo__wrap">
<img alt="2026년 상반기 성동문화재단 전시실 정기대관 모집 공고3번째 파일" src="/DATA/bbs/183/2025/11/06/2025110611142441710A0007E6FD2AE1C.jpg" tabindex="0"/>
<span class="p-photo__zoom" tabindex="0">
<a class="p-photo__link" href="/DATA/bbs/183/2025/11/06/2025110611142441710A0007E6FD2AE1C.jpg" title="새창">
<span class="skip">사진 확대보기</span>
<svg fill="rgba(255,255,255,.85)" focusable="false" height="18" width="20">
<use xlink:href="/common/images/program/p-icon.svg#expand-arrows"></use>
</svg>
</a>
</span>
</div>
</div>
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">○ 신청방법: 성동문화재단 (sdfac.or.kr) → 문화/축제/전시 → 대관신청 → 전시 대관신청<br/>  - [붙임1] 공고문에 ''대관 제외 기간'' 확인 후 기간 신청</div></td></body></html>', '사진 확대보기 ○ 신청방법: 성동문화재단 (sdfac.or.kr) → 문화/축제/전시 → 대관신청 → 전시 대관신청 - [붙임1] 공고문에 ''대관 제외 기간'' 확인 후 기간 신청', '1120000000', 'https://www.sd.go.kr/DATA/bbs/183/2025/11/06/2025110611142441710A0007E6FD2AE1C.jpg', '2025-11-06 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076134/view.do?mid=ID05_040101', '중증열성혈소판감소증후군(SFTS) 진단·치료 의료기관 현황 안내', '09f34350b5861d49d693038b308bc0ec', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="중증열성혈소판감소증후군(SFTS)이란? - 중증열성혈소판감소증후군 바이러스에 감염된 참진드기에 물려서 감염되는 바이러스성 질환으로, 주로 4월부터 11월 사이에 발생합니다.  - 드물지만 SFTS에 감염된 사람 또는 동물의 혈액이나 체액에 노출될 경우 사람에게 전파 될 수 있으며,    중증열성혈소판감소증후군에 감염된  동물(개, 고양이 등)에 의해 사람에게 전파도 가능합니다.   중증열성혈소판감소증후군(SFTS)의 증상 - 감염 후 잠복기 5~14일(평균 9일)가 지나고 나면 3~10일 동안 고열(38~40℃까지)이 지속됩니다. 이때 혈액검사를 해보면 환자의 혈소판이 감소해있고 백혈구수치도  감소되어있는 것으로 확인되는 경우가 많습니다. 중증의 경우 다발성 장기부전이나 신경계 증상으로 이어질 수 있습니다.  - 구역감, 구토 및 설사 등 소화기 증상이 나타나고, 림프절이 커진 채로 1~2주 이상 지속되기도 합니다.   중증의 경우, 다발성 장기부전(콩팥기능 저하, 혈압저하 등)이나 신경계증상(근육 잔떨림 등), 혼수상태 등이 발생합니다. -중증열성혈소판감소증후군은 병증의 진행 속도가 빠르며, 치명률이 약 20%로 다른 감염병보다 높아, 환자를 조기에 발견하여 적기에 치료하는 것이 중요합니다.   중증열성혈소판감소증후군(SFTS)의 치료 - 아직 효과가 입증된 백신과 치료제가 없습니다. 따라서 보존적 치료 즉, 탈수가 심하면 수액을 맞고, 혈압이 떨어지면 혈압상승제 주사를 맞으며,   콩팥기능 부전이 오면 투석을 하는 등 증상에 맞춰 치료를 받는 것이 중요합니다. - 최선의 치료에도 불구하고 중증열성혈소판감소증후군에 감염된 환자들 중 10~30%의 환자가 사망합니다. 따라서 감염된 경우 반드시 전문 의료진이 있는  병원에 입원하여 치료하는 것이 원칙입니다. (진드기에 물린 뒤 진드기를 병원에 가져가면 진단에 도움이 됩니다. 잡지못했다면 휴대폰으로 비슷한 사진을 찾아 저장)    중증열성혈소판감소증후군(SFTS)의 예방 - 백신이나 치료제가 없기 때문에, 진드기에 물리지 않도록 예방하는 것이 가장 중요합니다.  - 풀숲·숲길 등 진드기가 많은 장소에서는 긴소매, 긴 바지, 긴 양말을 착용합니다. 바지단은 양말 안에 넣고, 발을 완전히 덮는 신발을 신으면 진드기 침투를 줄일 수 있습니다. - 풀밭에서 옷을 벗어두거나 그대로 눕지 않습니다. 돗자리를 사용하고, 사용한 돗자리는 잘 털어 햇볕에 말려 관리합니다. - 풀밭에서 용변을 보는 등 피부가 노출되는 행동은 피합니다. - 등산 시 정해진 탐방로를 이용하고, 진드기를 옮길 수 있는 야생동물과의 접촉도 자제합니다. - 집에 돌아와 옷을 털고 바로 세탁하고, 샤워하면서 몸에 진드기가 붙어있는지 확인합니다.  중증열성혈소판감소증후군(SFTS)진단, 치료 의료기관 (강남구)    종별구분 의료기관명 의료기관 주소(도로명) 연락처 비고   ①상급종합 삼성서울병원 서울 강남구 일원로 81 1599-3114 진단, 치료 가능   ①상급종합 강남세브란스병원 서울 강남구 언주로 211  1599-6114 진단, 치료 가능   ②종합병원 베드로병원 서울 강남구 남부순환로 2633 1544-7522 진단검사만 가능    (출처 질병관리청 국가건강정보포털)"/>
<p><span style="font-size:20px;"><span style="color:#2980b9;"><strong><em><span style="background-color:#ffff99;">중증열성혈소판감소증후군(SFTS)이란?</span></em></strong></span><br/>
- 중증열성혈소판감소증후군 바이러스에 감염된 참진드기에 물려서 감염되는 바이러스성 질환으로, 주로 4월부터 11월 사이에 발생합니다. <br/>
- 드물지만 SFTS에 감염된 사람 또는 동물의 혈액이나 체액에 노출될 경우 사람에게 전파 될 수 있으며, <br/>
  중증열성혈소판감소증후군에 감염된  동물(개, 고양이 등)에 의해 사람에게 전파도 가능합니다. <br/>
<br/>
<span style="color:#2980b9;"><strong><em><span style="background-color:#ffff99;">중증열성혈소판감소증후군(SFTS)의 증상</span></em></strong></span><br/>
- 감염 후 잠복기 5~14일(평균 9일)가 지나고 나면 3~10일 동안 고열(38~40℃까지)이 지속됩니다. 이때 혈액검사를 해보면 환자의 혈소판이 감소해있고 백혈구수치도  감소되어있는 것으로 확인되는 경우가 많습니다. 중증의 경우 다발성 장기부전이나 신경계 증상으로 이어질 수 있습니다. <br/>
- 구역감, 구토 및 설사 등 소화기 증상이 나타나고, 림프절이 커진 채로 1~2주 이상 지속되기도 합니다.<br/>
  중증의 경우, 다발성 장기부전(콩팥기능 저하, 혈압저하 등)이나 신경계증상(근육 잔떨림 등), 혼수상태 등이 발생합니다.<br/>
-중증열성혈소판감소증후군은 병증의 진행 속도가 빠르며, 치명률이 약 20%로 다른 감염병보다 높아, 환자를 조기에 발견하여 적기에 치료하는 것이 중요합니다.<br/>
<br/>
<br/>
<span style="color:#2980b9;"><strong><em><span style="background-color:#ffff99;">중증열성혈소판감소증후군(SFTS)의 치료</span><br/>
- </em></strong></span>아직 효과가 입증된 백신과 치료제가 없습니다. 따라서 보존적 치료 즉, 탈수가 심하면 수액을 맞고, 혈압이 떨어지면 혈압상승제 주사를 맞으며,<br/>
  콩팥기능 부전이 오면 투석을 하는 등 증상에 맞춰 치료를 받는 것이 중요합니다.<br/>
- 최선의 치료에도 불구하고 중증열성혈소판감소증후군에 감염된 환자들 중 10~30%의 환자가 사망합니다. 따라서 감염된 경우 반드시 전문 의료진이 있는  병원에 입원하여 치료하는 것이 원칙입니다.<br/>
(진드기에 물린 뒤 진드기를 병원에 가져가면 진단에 도움이 됩니다. 잡지못했다면 휴대폰으로 비슷한 사진을 찾아 저장) <br/>
<br/>
<br/>
<span style="color:#2980b9;"><strong><em><span style="background-color:#ffff99;">중증열성혈소판감소증후군(SFTS)의 예방</span></em></strong></span><br/>
- 백신이나 치료제가 없기 때문에, 진드기에 물리지 않도록 예방하는 것이 가장 중요합니다. <br/>
- 풀숲·숲길 등 진드기가 많은 장소에서는 긴소매, 긴 바지, 긴 양말을 착용합니다. 바지단은 양말 안에 넣고, 발을 완전히 덮는 신발을 신으면 진드기 침투를 줄일 수 있습니다.<br/>
- 풀밭에서 옷을 벗어두거나 그대로 눕지 않습니다. 돗자리를 사용하고, 사용한 돗자리는 잘 털어 햇볕에 말려 관리합니다.<br/>
- 풀밭에서 용변을 보는 등 피부가 노출되는 행동은 피합니다.<br/>
- 등산 시 정해진 탐방로를 이용하고, 진드기를 옮길 수 있는 야생동물과의 접촉도 자제합니다.<br/>
- 집에 돌아와 옷을 털고 바로 세탁하고, 샤워하면서 몸에 진드기가 붙어있는지 확인합니다.</span><br/>
<br/>
<span style="font-size:18px;"><span style="color:#2980b9;"><strong><em><span style="background-color:#ffff99;">중증열성혈소판감소증후군(SFTS)진단, 치료 의료기관 (강남구)</span></em></strong></span></span></p>
<table border="0" cellpadding="0" cellspacing="0" width="712">
<tbody>
<tr height="22">
<td height="22" style="text-align: center;" width="121">종별구분</td>
<td style="text-align: center;" width="141">의료기관명</td>
<td style="text-align: center;" width="226">의료기관 주소(도로명)</td>
<td style="text-align: center;" width="97">연락처</td>
<td style="text-align: center;" width="127">비고</td>
</tr>
<tr height="22">
<td height="22">①상급종합</td>
<td>삼성서울병원</td>
<td>서울 강남구 일원로 81</td>
<td>1599-3114</td>
<td>진단, 치료 가능</td>
</tr>
<tr height="22">
<td height="22">①상급종합</td>
<td>강남세브란스병원</td>
<td>서울 강남구 언주로 211 </td>
<td>1599-6114</td>
<td>진단, 치료 가능</td>
</tr>
<tr height="22">
<td height="22">②종합병원</td>
<td>베드로병원</td>
<td>서울 강남구 남부순환로 2633</td>
<td>1544-7522</td>
<td>진단검사만 가능</td>
</tr>
</tbody>
</table>
<span style="font-size:10px;">(출처 질병관리청 국가건강정보포털)</span>
</div></body></html>', '중증열성혈소판감소증후군(SFTS)이란? - 중증열성혈소판감소증후군 바이러스에 감염된 참진드기에 물려서 감염되는 바이러스성 질환으로, 주로 4월부터 11월 사이에 발생합니다. - 드물지만 SFTS에 감염된 사람 또는 동물의 혈액이나 체액에 노출될 경우 사람에게 전파 될 수 있으며, 중증열성혈소판감소증후군에 감염된 동물(개, 고양이 등)에 의해 사람에게 전파도', '1168000000', NULL, '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353348&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025년 서울런 신청 안내', '62a055904e95cf1f53da0db77b6fbfad', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">서울형 교육플랫폼  ''서울런（Seoul Learn)'' 은 서울런 학습콘텐츠 이용 수요가 있는 아동·청소년을 폭넓게 지원하오니, 많은 참여 바랍니다.<br/> <br/>＜ 서울런 운영개요 ＞<br/>○ 가입대상: 서울시 거주 만6세~24세이면서 아래 요건 중 하나에 해당하는 자<br/>- 중위소득 60% 이하（수급권자, 차상위계층 포함)<br/>- 법정 한부모가족, 청소년 한부모가족<br/>- 학교밖 청소년<br/>- 다문화가족<br/>- 북한이탈주민 청소년 및 북한이탈주민의 자녀<br/>- 국가보훈대상자（본인·배우자·자녀）<br/>- 가족돌봄청년(중위소득 120% 이하)<br/>- 가족쉼터 보호아동, 관외 거주 市 아동보호시설 보호아동<br/>- 건강장애학생 등<br/>○ 가입방법 : 서울런（https://slearn.seoul.go.kr） 홈페이지에서 신청<br/>○ 지원내용 : 유명 온라인 강의 및 1:1 대학생 멘토링 서비스 무료 제공<br/>○ 문 의 : 고객센터 1533-0909</div></td></body></html>', '서울형 교육플랫폼 ''서울런（Seoul Learn)'' 은 서울런 학습콘텐츠 이용 수요가 있는 아동·청소년을 폭넓게 지원하오니, 많은 참여 바랍니다. ＜ 서울런 운영개요 ＞ ○ 가입대상: 서울시 거주 만6세~24세이면서 아래 요건 중 하나에 해당하는 자 - 중위소득 60% 이하（수급권자, 차상위계층 포함) - 법정 한부모가족, 청소년 한부모가족 - 학교밖 청소', '1120000000', NULL, '2025-11-05 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353468&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2026학년도 성동구 고등학교 입학설명회 영상(유튜브)링크 및 책자 자료 게시', 'a165a189645e9d503ec8b87bbcc9bad3', '<html><body><td class="p-table__content" colspan="2" title="내용">
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">2026학년도 성동구 고등학교 입학설명회 영상 링크와 자료를 다음과 같이 안내해 드립니다 <br/> <br/>* 성동구청 유튜브 https://www.youtube.com/watch?v=U-XsNHd0U7o<br/>  - 1부 특강 및 2부 학교별 설명회<br/>    (※ 설명회 책자는 첨부파일 참고)<br/> <br/>성동구청 교육지원과 ☎ 02-2286-5853</div></td></body></html>', '2026학년도 성동구 고등학교 입학설명회 영상 링크와 자료를 다음과 같이 안내해 드립니다 * 성동구청 유튜브 https://www.youtube.com/watch?v=U-XsNHd0U7o - 1부 특강 및 2부 학교별 설명회 (※ 설명회 책자는 첨부파일 참고) 성동구청 교육지원과 ☎ 02-2286-5853', '1120000000', NULL, '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076133/view.do?mid=ID05_040101', '마약 물류기지 된 한국... 불법 마약 밀수 급증', '15cc9701c6b2d5927f7032e50e53913e', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value=" □ 관련 기사 (클릭하면 해당 기사로 연결됩니다) 마약 물류기지 된 한국… 1년새 코카인·필로폰 압수 3.6배 급증   제주 해안서 한달새 ‘茶포장지 마약’ 4차례 발견… 해상밀수 비상    □ 마약 처벌    ○  아래 행위는 모두 불법이며 처벌 대상입니다!     - 마약류가 숨겨져 있는 물건 운반, 보관, 관리 불법!     - 불법 마약류를 누군가에게 판매하는 매매 행위     - 국내 또는 해외에서 불법 마약류 투약     - 불법 마약류 제조, 조제     - 외국에서 불법 마약류 수출입    ○ 어떠한 유혹에도 단호하게 거절하세요!     - 마약 거래는 주로 SNS를 통해서 비대면으로 빠르게 이루어집니다.     - 호기심으로 시작한 단 한번의 마약으로 중독과 범죄의 늪에 빠질 수 있습니다.    ○ 마약 도움이 필요할 때     - 마약 범죄가 의심될 때: 112(경찰청)     - 마약 밀수입 신고: 125(관세청)     - 24시간 원스톱 마약류 상담 서비스: 1342     - 혹시... 나도 모르게 마약에? 보건소 마약류 익명 검사(02-3423-7151)     - 마약 중독 치료와 재활이 필요하면: 서울시 마약관리 센터(02-300-8114)   출처: 서울시 마약 예방 캠페인  "/>
<br/>
<span style="font-size:18px;">□ <strong>관련 기사</strong></span><br/>
(클릭하면 해당 기사로 연결됩니다)
<p class="0"><span style="line-height:140%"><span style="text-autospace:none"><a href="https://n.news.naver.com/mnews/article/023/0003938034"><u style="text-underline:#0000ff single"><span style="font-family:굴림"><span style="color:#0000ff">마약 물류기지 된 한국</span></span></u><u style="text-underline:#0000ff single"><span style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#0000ff">… </span></span></span></u><u style="text-underline:#0000ff single"><span lang="EN-US" style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#0000ff">1</span></span></span></u><u style="text-underline:#0000ff single"><span style="font-family:굴림"><span style="color:#0000ff">년새 코카인</span></span></u><u style="text-underline:#0000ff single"><span lang="EN-US" style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#0000ff">·</span></span></span></u><u style="text-underline:#0000ff single"><span style="font-family:굴림"><span style="color:#0000ff">필로폰 압수 </span></span></u><u style="text-underline:#0000ff single"><span lang="EN-US" style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#0000ff">3.6</span></span></span></u><u style="text-underline:#0000ff single"><span style="font-family:굴림"><span style="color:#0000ff">배 급증</span></span></u></a></span></span><br/>
 </p>
<p class="0"><a href="https://n.news.naver.com/mnews/article/020/0003672134"><span style="line-height:140%"><span style="text-autospace:none"><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="color:#800080">제주 해안서 한달새 </span></span></u><u style="text-underline:#800080 single"><span lang="EN-US" style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#800080">‘</span></span></span></u><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#800080">茶</span></span></span></u><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="color:#800080">포장지 마약</span></span></u><u style="text-underline:#800080 single"><span lang="EN-US" style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#800080">’ 4</span></span></span></u><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="color:#800080">차례 발견</span></span></u><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#800080">… </span></span></span></u><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="color:#800080">해상밀수 비상</span></span></u></span></span></a></p>
<div class="hwp_editor_board_content" data-hjsonver="1.0" data-jsonlen="7930" id="hwpEditorBoardContent"><br/>
<br/>
<br/>
<span style="font-size:18px;">□ <strong>마약 처벌</strong></span><br/>
<br/>
  ○  <span style="font-size:18px;">아래 행위는 모두 불법이며 처벌 대상입니다!</span><br/>
    - 마약류가 숨겨져 있는 물건 운반, 보관, 관리 불법!<br/>
    - 불법 마약류를 누군가에게 판매하는 매매 행위<br/>
    - 국내 또는 해외에서 불법 마약류 투약<br/>
    - 불법 마약류 제조, 조제<br/>
    - 외국에서 불법 마약류 수출입<br/>
<br/>
  ○ <span style="font-size:18px;">어떠한 유혹에도 단호하게 거절하세요!</span><br/>
    - 마약 거래는 주로 SNS를 통해서 비대면으로 빠르게 이루어집니다.<br/>
    - 호기심으로 시작한 단 한번의 마약으로 중독과 범죄의 늪에 빠질 수 있습니다.<br/>
<br/>
  ○ <span style="font-size:18px;">마약 도움이 필요할 때</span><br/>
    - 마약 범죄가 의심될 때: 112(경찰청)<br/>
    - 마약 밀수입 신고: 125(관세청)<br/>
    - 24시간 원스톱 마약류 상담 서비스: 1342<br/>
    - 혹시... 나도 모르게 마약에? 보건소 마약류 익명 검사(02-3423-7151)<br/>
    - 마약 중독 치료와 재활이 필요하면: 서울시 마약관리 센터(02-300-8114)<br/>
<br/>
<br/>
출처: 서울시 마약 예방 캠페인</div>
<p class="0"></p>
</div></body></html>', '□ 관련 기사 (클릭하면 해당 기사로 연결됩니다) 마약 물류기지 된 한국 … 1 년새 코카인 · 필로폰 압수 3.6 배 급증 제주 해안서 한달새 ‘ 茶 포장지 마약 ’ 4 차례 발견 … 해상밀수 비상 □ 마약 처벌 ○ 아래 행위는 모두 불법이며 처벌 대상입니다! - 마약류가 숨겨져 있는 물건 운반, 보관, 관리 불법! - 불법 마약류를 누군가에게 판매하는 ', '1168000000', NULL, '2025-11-07 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076135/view.do?mid=ID05_040101', '중국 수입식품 해외생산기업 등록관리 규정 주요 개정사항 알림', '6a6629d44b791dd0d58a446670a0cf44', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="식품의약품안전처 위해정보과-3427(2025. 11. 6.)호, 식품안전관리 관련 제외국 정보제공과 관련된 내용입니다.  식품의약품안전처는 해외 위해정보와 제외국 최신 동향을 수집 및 분석하여 관련 부서나 기관 등에 정보를 제공하여 신속하게 대응할 수 있도록 업무를 수행하고 있습니다.  이와 관련하여 중국의 수입식품 해외생산기업 등록관리 규정 주요 개정 사항 정보가 있어, 다음과 같이 제공하여 드리니 중국으로 제품을 생산·수출하는 관내 제조업체에서는 중국에 수출 시 참고하시기 바랍니다. 감사합니다.  □ 주요 내용   ○ 중국 해관총서는 수입식품 무역 규모의 지속적 증가, 해외 생산기업 등록 신청의 급증에 따라 수입식품 안전확보 및 무역 원활화를 촉진할 수 있는 제도개선의 필요성에 따라 개정됨   ○ 25년 10월 14일「수입식품 해외생산기업 등록관리 규정」최종안을 발표함(시행 26년 6월 1일)     - 해외 식품안전 주관 당국와 식품기업의 책임 명확화 및 목록 관리체계 도입     - 식품유형별 분류관리 체계 구축, 절차적 편의 제공 및 위반 기업에 엄정한 제재 적용     - 등록·연장·감독 등 절차 조항 정비하여 제도의 예측 가능성과 행정집행의 유연성 강화  ※ 상세내용은 붙임파일에 있는 원문자료 참조"/>
							
									
											식품의약품안전처 위해정보과-3427(2025. 11. 6.)호, ''식품안전관리 관련 제외국 정보제공''과 관련된 내용입니다.<br/>
<br/>
식품의약품안전처는 해외 위해정보와 제외국 최신 동향을 수집 및 분석하여 관련 부서나 기관 등에 정보를 제공하여 신속하게 대응할 수 있도록 업무를 수행하고 있습니다.<br/>
<br/>
이와 관련하여 중국의 수입식품 해외생산기업 등록관리 규정 주요 개정 사항 정보가 있어, 다음과 같이 제공하여 드리니 중국으로 제품을 생산·수출하는 관내 제조업체에서는 중국에 수출 시 참고하시기 바랍니다. 감사합니다.<br/>
<br/>
□ 주요 내용<br/>
  ○ 중국 해관총서는 수입식품 무역 규모의 지속적 증가, 해외 생산기업 등록 신청의 급증에 따라 수입식품 안전확보 및 무역 원활화를 촉진할 수 있는 제도개선의 필요성에 따라 개정됨<br/>
  ○ ''25년 10월 14일「수입식품 해외생산기업 등록관리 규정」최종안을 발표함(시행 ''26년 6월 1일)<br/>
    - 해외 식품안전 주관 당국와 식품기업의 책임 명확화 및 목록 관리체계 도입<br/>
    - 식품유형별 분류관리 체계 구축, 절차적 편의 제공 및 위반 기업에 엄정한 제재 적용<br/>
    - 등록·연장·감독 등 절차 조항 정비하여 제도의 예측 가능성과 행정집행의 유연성 강화<br/>
<br/>
※ 상세내용은 붙임파일에 있는 원문자료 참조
										
								
						
						
						
						
						
						
						
						
						
						
					</div></body></html>', '식품의약품안전처 위해정보과-3427(2025. 11. 6.)호, ''식품안전관리 관련 제외국 정보제공''과 관련된 내용입니다. 식품의약품안전처는 해외 위해정보와 제외국 최신 동향을 수집 및 분석하여 관련 부서나 기관 등에 정보를 제공하여 신속하게 대응할 수 있도록 업무를 수행하고 있습니다. 이와 관련하여 중국의 수입식품 해외생산기업 등록관리 규정 주요 개정 사', '1168000000', NULL, '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076129/view.do?mid=ID05_040101', '2026년도 강남구 생활임금 안내', 'f0a0a69a8af1413b05f882e855bf8ced', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="   □ 생활임금 : 12,121원(시급)    □ 적용기간 : 2026. 1. 1. ~ 12. 31.   □ 적용기준 : 근로기준법상 통상임금   □ 적용대상 : 강남구 및 출자·출연기관 소속 근로자    ※ 자세한 내용은 붙임 고시문 참조   "/>
<strong>&lt; 2026년 강남구 생활임금 &gt; <br/>
<br/>
□ 생활임금 : 12,121원(시급)  <br/>
<br/>
□ 적용기간 : 2026. 1. 1. ~ 12. 31. <br/>
<br/>
□ 적용기준 : 근로기준법상 통상임금 <br/>
<br/>
□ 적용대상 : 강남구 및 출자·출연기관 소속 근로자 <br/>
<br/>
 ※ 자세한 내용은 붙임 고시문 참조 <br/>
 </strong>
</div></body></html>', '< 2026년 강남구 생활임금 > □ 생활임금 : 12,121원(시급) □ 적용기간 : 2026. 1. 1. ~ 12. 31. □ 적용기준 : 근로기준법상 통상임금 □ 적용대상 : 강남구 및 출자·출연기관 소속 근로자 ※ 자세한 내용은 붙임 고시문 참조', '1168000000', NULL, '2025-11-05 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076130/view.do?mid=ID05_040101', '코로나19 예방접종 피해보상 신청 서류 안내', '7431ef583561459b32dbe3113d490c0a', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="코로나바이러스감염증-19 예방접종 피해보상 등에 관한 특별법에 따른 코로나19 예방접종 피해보상 안내드립니다.  □ 접수대상 : 2021. 2. 26. ~ 2024. 6. 30. 내 코로나19 예방접종 후 이상반응 발생자 □ 접수서류 : 코로나19 예방접종 피해보상 신청 관련 서식(첨부파일 참조) □ 접수장소 : 강남구보건소 3층 질병관리과 ※ 전화(02-3423-7106)로 구비서류 확인 후 방문하여 주시기 바랍니다. "/>
<p>코로나바이러스감염증-19 예방접종 피해보상 등에 관한 특별법에 따른 코로나19 예방접종 피해보상 안내드립니다.<br/>
<br/>
□ 접수대상 : 2021. 2. 26. ~ 2024. 6. 30. 내 코로나19 예방접종 후 이상반응 발생자<br/>
□ 접수서류 : 코로나19 예방접종 피해보상 신청 관련 서식(첨부파일 참조)<br/>
□ 접수장소 : 강남구보건소 3층 질병관리과<br/>
※ 전화(02-3423-7106)로 구비서류 확인 후 방문하여 주시기 바랍니다.</p>
</div></body></html>', '코로나바이러스감염증-19 예방접종 피해보상 등에 관한 특별법에 따른 코로나19 예방접종 피해보상 안내드립니다. □ 접수대상 : 2021. 2. 26. ~ 2024. 6. 30. 내 코로나19 예방접종 후 이상반응 발생자 □ 접수서류 : 코로나19 예방접종 피해보상 신청 관련 서식(첨부파일 참조) □ 접수장소 : 강남구보건소 3층 질병관리과 ※ 전화(02-3', '1168000000', NULL, '2025-11-07 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076128/view.do?mid=ID05_040101', '2026학년도 대학수학능력시험 교통대책 안내', '08946af493b9b27ab69ea451d7b14d6f', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value=""/>
<img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/11/05/1ae21b23-ee93-4163-bf79-55dfbfbeefea.jpg" style="width: 992px; height: 1403px;"/>
</div></body></html>', '2026학년도 대학수학능력시험 교통대책 안내', '1168000000', 'https://www.gangnam.go.kr/upload/editor/2025/11/05/1ae21b23-ee93-4163-bf79-55dfbfbeefea.jpg', '2025-11-05 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076126/view.do?mid=ID05_040101', '안전신문고 서비스 재개에 따른 불법주정차 주민신고제 운영 안내', '9b51107ddbcee794c7d03db06281b4f6', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="국가정보자원관리원(이하 국정자원) 화재로 중단된 안전신문고 서비스가 11월 5일 이후로 재개됩니다.  이에 따른 강남구 신고대상 및 신고기한을 다음과 같이 운영하오니, 참고하여 주시기 바랍니다.   ○ 신고대상: 시스템 장애기간(9.24.~11.4.) 내 안전신문고 앱으로 촬영된 불법주정차 주민신고  ○ 신고기한: 안전신문고 서비스 재개일로부터 3일 이내(11.5.(수)~11.7.(금)) ※ 접수된 순으로 처리되며, 일시적 신고 집중으로 기존 민원 처리 기한 7일보다 늦어질 수 있음 "/>
<p>국가정보자원관리원(이하 국정자원) 화재로 중단된 안전신문고 서비스가 11월 5일 이후로 재개됩니다.<br/>
<br/>
이에 따른 강남구 신고대상 및 신고기한을 다음과 같이 운영하오니, 참고하여 주시기 바랍니다.<br/>
 </p>
<p>○ 신고대상: 시스템 장애기간(9.24.~11.4.) 내 ''안전신문고'' 앱으로 촬영된 불법주정차 주민신고 </p>
<p>○ 신고기한: <strong>안전신문고 서비스 재개일로부터 3일 이내(11.5.(수)~11.7.(금))</strong></p>
<p class="0"><span style="font-family:돋음;"><span style="letter-spacing:0pt">※ </span>접수된 순으로 처리되며<span lang="EN-US" style="letter-spacing:0pt">, </span>일시적 신고 집중으로 기존 민원 처리 기한 <span lang="EN-US" style="letter-spacing:0pt">7</span>일보다 늦어질 수 있음</span></p>
</div></body></html>', '국가정보자원관리원(이하 국정자원) 화재로 중단된 안전신문고 서비스가 11월 5일 이후로 재개됩니다. 이에 따른 강남구 신고대상 및 신고기한을 다음과 같이 운영하오니, 참고하여 주시기 바랍니다. ○ 신고대상: 시스템 장애기간(9.24.~11.4.) 내 ''안전신문고'' 앱으로 촬영된 불법주정차 주민신고 ○ 신고기한: 안전신문고 서비스 재개일로부터 3일 이내(11', '1168000000', NULL, '2025-11-04 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '성동구청') AND (crawlsite_url LIKE '%selectBbsNttList%' OR (crawlsite_url LIKE '%bbsNo=183%' AND crawlsite_url LIKE '%key=1472%')) LIMIT 1), 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353384&&pageUnit=10&key=1472&nttShowPd=36&pageIndex=1', '2025년 MBN 서울마라톤 개최 관련 교통통제 안내（11.16.일）', '0e4fbd543109f9afa61638ab1c5ecb71', '<html><body><td class="p-table__content" colspan="2" title="내용">
<div class="preview_frame">
</div>
<script src="/common/js/autolink-min.js"></script>
<script>
		$(function() {
			$.each($(''.ntt_cn_container''), function(idx, tg) {
			    $(this).html($(this).html().autoLink({ target: "_blank" }));
			});
		});
		</script>
<div class="ntt_cn_container">「2025 MBN 서울마라톤」개최에 따른 우리 구 인근 일부구간 차량통제가 시행될 예정으로,<br/> 대중교통 이용에 참고해 주시기 바랍니다.<br/> <br/>  □ 행사개요<br/>    ○ 대  회  명:「2025 MBN 서울마라톤」<br/>    ○ 통제일시: 2025. 11. 16.（일）06:00~11:30 （구간별 통제안내문 참조）<br/>    ○ 구        간: 광화문광장（출발지）~ 잠실종합운동장（도착지）<br/>       * 통제구간: 동대문구청사거리~신답지하차도~답십리역~장한평역~군자교（08:20~10:30）<br/>    ○ 주    최: MBN, 매일경제</div></td></body></html>', '「2025 MBN 서울마라톤」개최에 따른 우리 구 인근 일부구간 차량통제가 시행될 예정으로, 대중교통 이용에 참고해 주시기 바랍니다. □ 행사개요 ○ 대 회 명:「2025 MBN 서울마라톤」 ○ 통제일시: 2025. 11. 16.（일）06:00~11:30 （구간별 통제안내문 참조） ○ 구 간: 광화문광장（출발지）~ 잠실종합운동장（도착지） * 통제구간: 동대', '1120000000', NULL, '2025-11-06 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076132/view.do?mid=ID05_040101', '마약 밀반입 신고는 국번 없이 125. 불법 마약 근절... 서울세관과 강남구보건소가 함께 합니다.', '52f9ebadb718602898ec24143a997a8f', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="불법 마약 근절 서울세관과 강남구보건소가 함께 합니다.   마약 밀반입 신고는 국번 없이 125.       "/>
							
									
											불법 마약 근절<br/>
서울세관과 강남구보건소가 함께 합니다. <br/>
<br/>
<strong>마약 밀반입 신고는 국번 없이 125.</strong><br/>
<br/>
<br/>
<img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/11/07/5b49eb87-6abe-4cc4-8a41-a3f6d11d6e3e.pdf"/><img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/11/07/fdf3e12c-09b0-4691-acbd-d175e14e40ab.jpg" style="width: 800px; height: 1422px;"/><br/>
<br/>
<br/>
 
										
								
						
						
						
						
						
						
						
						
						
						
					</div></body></html>', '불법 마약 근절 서울세관과 강남구보건소가 함께 합니다. 마약 밀반입 신고는 국번 없이 125.', '1168000000', 'https://www.gangnam.go.kr/upload/editor/2025/11/07/5b49eb87-6abe-4cc4-8a41-a3f6d11d6e3e.pdf', '2025-11-07 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076134/view.do?mid=ID05_040101', '중증열성혈소판감소증후군(SFTS) 진단·치료 의료기관 현황 안내', '09f34350b5861d49d693038b308bc0ec', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="중증열성혈소판감소증후군(SFTS)이란? - 중증열성혈소판감소증후군 바이러스에 감염된 참진드기에 물려서 감염되는 바이러스성 질환으로, 주로 4월부터 11월 사이에 발생합니다.  - 드물지만 SFTS에 감염된 사람 또는 동물의 혈액이나 체액에 노출될 경우 사람에게 전파 될 수 있으며,    중증열성혈소판감소증후군에 감염된  동물(개, 고양이 등)에 의해 사람에게 전파도 가능합니다.   중증열성혈소판감소증후군(SFTS)의 증상 - 감염 후 잠복기 5~14일(평균 9일)가 지나고 나면 3~10일 동안 고열(38~40℃까지)이 지속됩니다. 이때 혈액검사를 해보면 환자의 혈소판이 감소해있고 백혈구수치도  감소되어있는 것으로 확인되는 경우가 많습니다. 중증의 경우 다발성 장기부전이나 신경계 증상으로 이어질 수 있습니다.  - 구역감, 구토 및 설사 등 소화기 증상이 나타나고, 림프절이 커진 채로 1~2주 이상 지속되기도 합니다.   중증의 경우, 다발성 장기부전(콩팥기능 저하, 혈압저하 등)이나 신경계증상(근육 잔떨림 등), 혼수상태 등이 발생합니다. -중증열성혈소판감소증후군은 병증의 진행 속도가 빠르며, 치명률이 약 20%로 다른 감염병보다 높아, 환자를 조기에 발견하여 적기에 치료하는 것이 중요합니다.   중증열성혈소판감소증후군(SFTS)의 치료 - 아직 효과가 입증된 백신과 치료제가 없습니다. 따라서 보존적 치료 즉, 탈수가 심하면 수액을 맞고, 혈압이 떨어지면 혈압상승제 주사를 맞으며,   콩팥기능 부전이 오면 투석을 하는 등 증상에 맞춰 치료를 받는 것이 중요합니다. - 최선의 치료에도 불구하고 중증열성혈소판감소증후군에 감염된 환자들 중 10~30%의 환자가 사망합니다. 따라서 감염된 경우 반드시 전문 의료진이 있는  병원에 입원하여 치료하는 것이 원칙입니다. (진드기에 물린 뒤 진드기를 병원에 가져가면 진단에 도움이 됩니다. 잡지못했다면 휴대폰으로 비슷한 사진을 찾아 저장)    중증열성혈소판감소증후군(SFTS)의 예방 - 백신이나 치료제가 없기 때문에, 진드기에 물리지 않도록 예방하는 것이 가장 중요합니다.  - 풀숲·숲길 등 진드기가 많은 장소에서는 긴소매, 긴 바지, 긴 양말을 착용합니다. 바지단은 양말 안에 넣고, 발을 완전히 덮는 신발을 신으면 진드기 침투를 줄일 수 있습니다. - 풀밭에서 옷을 벗어두거나 그대로 눕지 않습니다. 돗자리를 사용하고, 사용한 돗자리는 잘 털어 햇볕에 말려 관리합니다. - 풀밭에서 용변을 보는 등 피부가 노출되는 행동은 피합니다. - 등산 시 정해진 탐방로를 이용하고, 진드기를 옮길 수 있는 야생동물과의 접촉도 자제합니다. - 집에 돌아와 옷을 털고 바로 세탁하고, 샤워하면서 몸에 진드기가 붙어있는지 확인합니다.  중증열성혈소판감소증후군(SFTS)진단, 치료 의료기관 (강남구)    종별구분 의료기관명 의료기관 주소(도로명) 연락처 비고   ①상급종합 삼성서울병원 서울 강남구 일원로 81 1599-3114 진단, 치료 가능   ①상급종합 강남세브란스병원 서울 강남구 언주로 211  1599-6114 진단, 치료 가능   ②종합병원 베드로병원 서울 강남구 남부순환로 2633 1544-7522 진단검사만 가능    (출처 질병관리청 국가건강정보포털)"/>
<p><span style="font-size:20px;"><span style="color:#2980b9;"><strong><em><span style="background-color:#ffff99;">중증열성혈소판감소증후군(SFTS)이란?</span></em></strong></span><br/>
- 중증열성혈소판감소증후군 바이러스에 감염된 참진드기에 물려서 감염되는 바이러스성 질환으로, 주로 4월부터 11월 사이에 발생합니다. <br/>
- 드물지만 SFTS에 감염된 사람 또는 동물의 혈액이나 체액에 노출될 경우 사람에게 전파 될 수 있으며, <br/>
  중증열성혈소판감소증후군에 감염된  동물(개, 고양이 등)에 의해 사람에게 전파도 가능합니다. <br/>
<br/>
<span style="color:#2980b9;"><strong><em><span style="background-color:#ffff99;">중증열성혈소판감소증후군(SFTS)의 증상</span></em></strong></span><br/>
- 감염 후 잠복기 5~14일(평균 9일)가 지나고 나면 3~10일 동안 고열(38~40℃까지)이 지속됩니다. 이때 혈액검사를 해보면 환자의 혈소판이 감소해있고 백혈구수치도  감소되어있는 것으로 확인되는 경우가 많습니다. 중증의 경우 다발성 장기부전이나 신경계 증상으로 이어질 수 있습니다. <br/>
- 구역감, 구토 및 설사 등 소화기 증상이 나타나고, 림프절이 커진 채로 1~2주 이상 지속되기도 합니다.<br/>
  중증의 경우, 다발성 장기부전(콩팥기능 저하, 혈압저하 등)이나 신경계증상(근육 잔떨림 등), 혼수상태 등이 발생합니다.<br/>
-중증열성혈소판감소증후군은 병증의 진행 속도가 빠르며, 치명률이 약 20%로 다른 감염병보다 높아, 환자를 조기에 발견하여 적기에 치료하는 것이 중요합니다.<br/>
<br/>
<br/>
<span style="color:#2980b9;"><strong><em><span style="background-color:#ffff99;">중증열성혈소판감소증후군(SFTS)의 치료</span><br/>
- </em></strong></span>아직 효과가 입증된 백신과 치료제가 없습니다. 따라서 보존적 치료 즉, 탈수가 심하면 수액을 맞고, 혈압이 떨어지면 혈압상승제 주사를 맞으며,<br/>
  콩팥기능 부전이 오면 투석을 하는 등 증상에 맞춰 치료를 받는 것이 중요합니다.<br/>
- 최선의 치료에도 불구하고 중증열성혈소판감소증후군에 감염된 환자들 중 10~30%의 환자가 사망합니다. 따라서 감염된 경우 반드시 전문 의료진이 있는  병원에 입원하여 치료하는 것이 원칙입니다.<br/>
(진드기에 물린 뒤 진드기를 병원에 가져가면 진단에 도움이 됩니다. 잡지못했다면 휴대폰으로 비슷한 사진을 찾아 저장) <br/>
<br/>
<br/>
<span style="color:#2980b9;"><strong><em><span style="background-color:#ffff99;">중증열성혈소판감소증후군(SFTS)의 예방</span></em></strong></span><br/>
- 백신이나 치료제가 없기 때문에, 진드기에 물리지 않도록 예방하는 것이 가장 중요합니다. <br/>
- 풀숲·숲길 등 진드기가 많은 장소에서는 긴소매, 긴 바지, 긴 양말을 착용합니다. 바지단은 양말 안에 넣고, 발을 완전히 덮는 신발을 신으면 진드기 침투를 줄일 수 있습니다.<br/>
- 풀밭에서 옷을 벗어두거나 그대로 눕지 않습니다. 돗자리를 사용하고, 사용한 돗자리는 잘 털어 햇볕에 말려 관리합니다.<br/>
- 풀밭에서 용변을 보는 등 피부가 노출되는 행동은 피합니다.<br/>
- 등산 시 정해진 탐방로를 이용하고, 진드기를 옮길 수 있는 야생동물과의 접촉도 자제합니다.<br/>
- 집에 돌아와 옷을 털고 바로 세탁하고, 샤워하면서 몸에 진드기가 붙어있는지 확인합니다.</span><br/>
<br/>
<span style="font-size:18px;"><span style="color:#2980b9;"><strong><em><span style="background-color:#ffff99;">중증열성혈소판감소증후군(SFTS)진단, 치료 의료기관 (강남구)</span></em></strong></span></span></p>
<table border="0" cellpadding="0" cellspacing="0" width="712">
<tbody>
<tr height="22">
<td height="22" style="text-align: center;" width="121">종별구분</td>
<td style="text-align: center;" width="141">의료기관명</td>
<td style="text-align: center;" width="226">의료기관 주소(도로명)</td>
<td style="text-align: center;" width="97">연락처</td>
<td style="text-align: center;" width="127">비고</td>
</tr>
<tr height="22">
<td height="22">①상급종합</td>
<td>삼성서울병원</td>
<td>서울 강남구 일원로 81</td>
<td>1599-3114</td>
<td>진단, 치료 가능</td>
</tr>
<tr height="22">
<td height="22">①상급종합</td>
<td>강남세브란스병원</td>
<td>서울 강남구 언주로 211 </td>
<td>1599-6114</td>
<td>진단, 치료 가능</td>
</tr>
<tr height="22">
<td height="22">②종합병원</td>
<td>베드로병원</td>
<td>서울 강남구 남부순환로 2633</td>
<td>1544-7522</td>
<td>진단검사만 가능</td>
</tr>
</tbody>
</table>
<span style="font-size:10px;">(출처 질병관리청 국가건강정보포털)</span>
</div></body></html>', '중증열성혈소판감소증후군(SFTS)이란? - 중증열성혈소판감소증후군 바이러스에 감염된 참진드기에 물려서 감염되는 바이러스성 질환으로, 주로 4월부터 11월 사이에 발생합니다. - 드물지만 SFTS에 감염된 사람 또는 동물의 혈액이나 체액에 노출될 경우 사람에게 전파 될 수 있으며, 중증열성혈소판감소증후군에 감염된 동물(개, 고양이 등)에 의해 사람에게 전파도', '1168000000', NULL, '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076133/view.do?mid=ID05_040101', '마약 물류기지 된 한국... 불법 마약 밀수 급증', '15cc9701c6b2d5927f7032e50e53913e', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value=" □ 관련 기사 (클릭하면 해당 기사로 연결됩니다) 마약 물류기지 된 한국… 1년새 코카인·필로폰 압수 3.6배 급증   제주 해안서 한달새 ‘茶포장지 마약’ 4차례 발견… 해상밀수 비상    □ 마약 처벌    ○  아래 행위는 모두 불법이며 처벌 대상입니다!     - 마약류가 숨겨져 있는 물건 운반, 보관, 관리 불법!     - 불법 마약류를 누군가에게 판매하는 매매 행위     - 국내 또는 해외에서 불법 마약류 투약     - 불법 마약류 제조, 조제     - 외국에서 불법 마약류 수출입    ○ 어떠한 유혹에도 단호하게 거절하세요!     - 마약 거래는 주로 SNS를 통해서 비대면으로 빠르게 이루어집니다.     - 호기심으로 시작한 단 한번의 마약으로 중독과 범죄의 늪에 빠질 수 있습니다.    ○ 마약 도움이 필요할 때     - 마약 범죄가 의심될 때: 112(경찰청)     - 마약 밀수입 신고: 125(관세청)     - 24시간 원스톱 마약류 상담 서비스: 1342     - 혹시... 나도 모르게 마약에? 보건소 마약류 익명 검사(02-3423-7151)     - 마약 중독 치료와 재활이 필요하면: 서울시 마약관리 센터(02-300-8114)   출처: 서울시 마약 예방 캠페인  "/>
<br/>
<span style="font-size:18px;">□ <strong>관련 기사</strong></span><br/>
(클릭하면 해당 기사로 연결됩니다)
<p class="0"><span style="line-height:140%"><span style="text-autospace:none"><a href="https://n.news.naver.com/mnews/article/023/0003938034"><u style="text-underline:#0000ff single"><span style="font-family:굴림"><span style="color:#0000ff">마약 물류기지 된 한국</span></span></u><u style="text-underline:#0000ff single"><span style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#0000ff">… </span></span></span></u><u style="text-underline:#0000ff single"><span lang="EN-US" style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#0000ff">1</span></span></span></u><u style="text-underline:#0000ff single"><span style="font-family:굴림"><span style="color:#0000ff">년새 코카인</span></span></u><u style="text-underline:#0000ff single"><span lang="EN-US" style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#0000ff">·</span></span></span></u><u style="text-underline:#0000ff single"><span style="font-family:굴림"><span style="color:#0000ff">필로폰 압수 </span></span></u><u style="text-underline:#0000ff single"><span lang="EN-US" style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#0000ff">3.6</span></span></span></u><u style="text-underline:#0000ff single"><span style="font-family:굴림"><span style="color:#0000ff">배 급증</span></span></u></a></span></span><br/>
 </p>
<p class="0"><a href="https://n.news.naver.com/mnews/article/020/0003672134"><span style="line-height:140%"><span style="text-autospace:none"><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="color:#800080">제주 해안서 한달새 </span></span></u><u style="text-underline:#800080 single"><span lang="EN-US" style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#800080">‘</span></span></span></u><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#800080">茶</span></span></span></u><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="color:#800080">포장지 마약</span></span></u><u style="text-underline:#800080 single"><span lang="EN-US" style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#800080">’ 4</span></span></span></u><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="color:#800080">차례 발견</span></span></u><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="letter-spacing:0pt"><span style="color:#800080">… </span></span></span></u><u style="text-underline:#800080 single"><span style="font-family:굴림"><span style="color:#800080">해상밀수 비상</span></span></u></span></span></a></p>
<div class="hwp_editor_board_content" data-hjsonver="1.0" data-jsonlen="7930" id="hwpEditorBoardContent"><br/>
<br/>
<br/>
<span style="font-size:18px;">□ <strong>마약 처벌</strong></span><br/>
<br/>
  ○  <span style="font-size:18px;">아래 행위는 모두 불법이며 처벌 대상입니다!</span><br/>
    - 마약류가 숨겨져 있는 물건 운반, 보관, 관리 불법!<br/>
    - 불법 마약류를 누군가에게 판매하는 매매 행위<br/>
    - 국내 또는 해외에서 불법 마약류 투약<br/>
    - 불법 마약류 제조, 조제<br/>
    - 외국에서 불법 마약류 수출입<br/>
<br/>
  ○ <span style="font-size:18px;">어떠한 유혹에도 단호하게 거절하세요!</span><br/>
    - 마약 거래는 주로 SNS를 통해서 비대면으로 빠르게 이루어집니다.<br/>
    - 호기심으로 시작한 단 한번의 마약으로 중독과 범죄의 늪에 빠질 수 있습니다.<br/>
<br/>
  ○ <span style="font-size:18px;">마약 도움이 필요할 때</span><br/>
    - 마약 범죄가 의심될 때: 112(경찰청)<br/>
    - 마약 밀수입 신고: 125(관세청)<br/>
    - 24시간 원스톱 마약류 상담 서비스: 1342<br/>
    - 혹시... 나도 모르게 마약에? 보건소 마약류 익명 검사(02-3423-7151)<br/>
    - 마약 중독 치료와 재활이 필요하면: 서울시 마약관리 센터(02-300-8114)<br/>
<br/>
<br/>
출처: 서울시 마약 예방 캠페인</div>
<p class="0"></p>
</div></body></html>', '□ 관련 기사 (클릭하면 해당 기사로 연결됩니다) 마약 물류기지 된 한국 … 1 년새 코카인 · 필로폰 압수 3.6 배 급증 제주 해안서 한달새 ‘ 茶 포장지 마약 ’ 4 차례 발견 … 해상밀수 비상 □ 마약 처벌 ○ 아래 행위는 모두 불법이며 처벌 대상입니다! - 마약류가 숨겨져 있는 물건 운반, 보관, 관리 불법! - 불법 마약류를 누군가에게 판매하는 ', '1168000000', NULL, '2025-11-07 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076136/view.do?mid=ID05_040101', '2026 희망온돌 따뜻한 겨울나기 사업 안내', '2004fadb24b990f98357b7a34c1a56b2', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value=" "/>
<div style="text-align: center;"><img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/11/11/71ff6448-5143-43d9-a55a-84764cde8f43.jpg" style="width: 1000px; height: 1415px;"/></div>
</div></body></html>', '2026 희망온돌 따뜻한 겨울나기 사업 안내', '1168000000', 'https://www.gangnam.go.kr/upload/editor/2025/11/11/71ff6448-5143-43d9-a55a-84764cde8f43.jpg', '2025-11-11 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076127/view.do?mid=ID05_040101', '리콜제품 공지', '810d76335c35fa69d4747badb0be61b9', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="2025년 정기 제4차 안전성조사에서 위해성이 확인된 리콜제품 목록입니다.  기타 문의사항이 있는 경우 국가기술표준원 제품시장관리과(043-870-5421~9) 또는 한국제품안전관리원(1670-4920)으로 전화주시기 바랍니다."/>
							
									
											2025년 정기 제4차 안전성조사에서 위해성이 확인된 리콜제품 목록입니다.<br/>
<br/>
기타 문의사항이 있는 경우 국가기술표준원 제품시장관리과(043-870-5421~9) 또는 한국제품안전관리원(1670-4920)으로 전화주시기 바랍니다.
										
								
						
						
						
						
						
						
						
						
						
						
					</div></body></html>', '2025년 정기 제4차 안전성조사에서 위해성이 확인된 리콜제품 목록입니다. 기타 문의사항이 있는 경우 국가기술표준원 제품시장관리과(043-870-5421~9) 또는 한국제품안전관리원(1670-4920)으로 전화주시기 바랍니다.', '1168000000', NULL, '2025-11-05 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076129/view.do?mid=ID05_040101', '2026년도 강남구 생활임금 안내', 'f0a0a69a8af1413b05f882e855bf8ced', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="   □ 생활임금 : 12,121원(시급)    □ 적용기간 : 2026. 1. 1. ~ 12. 31.   □ 적용기준 : 근로기준법상 통상임금   □ 적용대상 : 강남구 및 출자·출연기관 소속 근로자    ※ 자세한 내용은 붙임 고시문 참조   "/>
<strong>&lt; 2026년 강남구 생활임금 &gt; <br/>
<br/>
□ 생활임금 : 12,121원(시급)  <br/>
<br/>
□ 적용기간 : 2026. 1. 1. ~ 12. 31. <br/>
<br/>
□ 적용기준 : 근로기준법상 통상임금 <br/>
<br/>
□ 적용대상 : 강남구 및 출자·출연기관 소속 근로자 <br/>
<br/>
 ※ 자세한 내용은 붙임 고시문 참조 <br/>
 </strong>
</div></body></html>', '< 2026년 강남구 생활임금 > □ 생활임금 : 12,121원(시급) □ 적용기간 : 2026. 1. 1. ~ 12. 31. □ 적용기준 : 근로기준법상 통상임금 □ 적용대상 : 강남구 및 출자·출연기관 소속 근로자 ※ 자세한 내용은 붙임 고시문 참조', '1168000000', NULL, '2025-11-05 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076135/view.do?mid=ID05_040101', '중국 수입식품 해외생산기업 등록관리 규정 주요 개정사항 알림', '6a6629d44b791dd0d58a446670a0cf44', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="식품의약품안전처 위해정보과-3427(2025. 11. 6.)호, 식품안전관리 관련 제외국 정보제공과 관련된 내용입니다.  식품의약품안전처는 해외 위해정보와 제외국 최신 동향을 수집 및 분석하여 관련 부서나 기관 등에 정보를 제공하여 신속하게 대응할 수 있도록 업무를 수행하고 있습니다.  이와 관련하여 중국의 수입식품 해외생산기업 등록관리 규정 주요 개정 사항 정보가 있어, 다음과 같이 제공하여 드리니 중국으로 제품을 생산·수출하는 관내 제조업체에서는 중국에 수출 시 참고하시기 바랍니다. 감사합니다.  □ 주요 내용   ○ 중국 해관총서는 수입식품 무역 규모의 지속적 증가, 해외 생산기업 등록 신청의 급증에 따라 수입식품 안전확보 및 무역 원활화를 촉진할 수 있는 제도개선의 필요성에 따라 개정됨   ○ 25년 10월 14일「수입식품 해외생산기업 등록관리 규정」최종안을 발표함(시행 26년 6월 1일)     - 해외 식품안전 주관 당국와 식품기업의 책임 명확화 및 목록 관리체계 도입     - 식품유형별 분류관리 체계 구축, 절차적 편의 제공 및 위반 기업에 엄정한 제재 적용     - 등록·연장·감독 등 절차 조항 정비하여 제도의 예측 가능성과 행정집행의 유연성 강화  ※ 상세내용은 붙임파일에 있는 원문자료 참조"/>
							
									
											식품의약품안전처 위해정보과-3427(2025. 11. 6.)호, ''식품안전관리 관련 제외국 정보제공''과 관련된 내용입니다.<br/>
<br/>
식품의약품안전처는 해외 위해정보와 제외국 최신 동향을 수집 및 분석하여 관련 부서나 기관 등에 정보를 제공하여 신속하게 대응할 수 있도록 업무를 수행하고 있습니다.<br/>
<br/>
이와 관련하여 중국의 수입식품 해외생산기업 등록관리 규정 주요 개정 사항 정보가 있어, 다음과 같이 제공하여 드리니 중국으로 제품을 생산·수출하는 관내 제조업체에서는 중국에 수출 시 참고하시기 바랍니다. 감사합니다.<br/>
<br/>
□ 주요 내용<br/>
  ○ 중국 해관총서는 수입식품 무역 규모의 지속적 증가, 해외 생산기업 등록 신청의 급증에 따라 수입식품 안전확보 및 무역 원활화를 촉진할 수 있는 제도개선의 필요성에 따라 개정됨<br/>
  ○ ''25년 10월 14일「수입식품 해외생산기업 등록관리 규정」최종안을 발표함(시행 ''26년 6월 1일)<br/>
    - 해외 식품안전 주관 당국와 식품기업의 책임 명확화 및 목록 관리체계 도입<br/>
    - 식품유형별 분류관리 체계 구축, 절차적 편의 제공 및 위반 기업에 엄정한 제재 적용<br/>
    - 등록·연장·감독 등 절차 조항 정비하여 제도의 예측 가능성과 행정집행의 유연성 강화<br/>
<br/>
※ 상세내용은 붙임파일에 있는 원문자료 참조
										
								
						
						
						
						
						
						
						
						
						
						
					</div></body></html>', '식품의약품안전처 위해정보과-3427(2025. 11. 6.)호, ''식품안전관리 관련 제외국 정보제공''과 관련된 내용입니다. 식품의약품안전처는 해외 위해정보와 제외국 최신 동향을 수집 및 분석하여 관련 부서나 기관 등에 정보를 제공하여 신속하게 대응할 수 있도록 업무를 수행하고 있습니다. 이와 관련하여 중국의 수입식품 해외생산기업 등록관리 규정 주요 개정 사', '1168000000', NULL, '2025-11-10 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076130/view.do?mid=ID05_040101', '코로나19 예방접종 피해보상 신청 서류 안내', '7431ef583561459b32dbe3113d490c0a', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="코로나바이러스감염증-19 예방접종 피해보상 등에 관한 특별법에 따른 코로나19 예방접종 피해보상 안내드립니다.  □ 접수대상 : 2021. 2. 26. ~ 2024. 6. 30. 내 코로나19 예방접종 후 이상반응 발생자 □ 접수서류 : 코로나19 예방접종 피해보상 신청 관련 서식(첨부파일 참조) □ 접수장소 : 강남구보건소 3층 질병관리과 ※ 전화(02-3423-7106)로 구비서류 확인 후 방문하여 주시기 바랍니다. "/>
<p>코로나바이러스감염증-19 예방접종 피해보상 등에 관한 특별법에 따른 코로나19 예방접종 피해보상 안내드립니다.<br/>
<br/>
□ 접수대상 : 2021. 2. 26. ~ 2024. 6. 30. 내 코로나19 예방접종 후 이상반응 발생자<br/>
□ 접수서류 : 코로나19 예방접종 피해보상 신청 관련 서식(첨부파일 참조)<br/>
□ 접수장소 : 강남구보건소 3층 질병관리과<br/>
※ 전화(02-3423-7106)로 구비서류 확인 후 방문하여 주시기 바랍니다.</p>
</div></body></html>', '코로나바이러스감염증-19 예방접종 피해보상 등에 관한 특별법에 따른 코로나19 예방접종 피해보상 안내드립니다. □ 접수대상 : 2021. 2. 26. ~ 2024. 6. 30. 내 코로나19 예방접종 후 이상반응 발생자 □ 접수서류 : 코로나19 예방접종 피해보상 신청 관련 서식(첨부파일 참조) □ 접수장소 : 강남구보건소 3층 질병관리과 ※ 전화(02-3', '1168000000', NULL, '2025-11-07 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076132/view.do?mid=ID05_040101', '마약 밀반입 신고는 국번 없이 125. 불법 마약 근절... 서울세관과 강남구보건소가 함께 합니다.', '52f9ebadb718602898ec24143a997a8f', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="불법 마약 근절 서울세관과 강남구보건소가 함께 합니다.   마약 밀반입 신고는 국번 없이 125.       "/>
							
									
											불법 마약 근절<br/>
서울세관과 강남구보건소가 함께 합니다. <br/>
<br/>
<strong>마약 밀반입 신고는 국번 없이 125.</strong><br/>
<br/>
<br/>
<img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/11/07/5b49eb87-6abe-4cc4-8a41-a3f6d11d6e3e.pdf"/><img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/11/07/fdf3e12c-09b0-4691-acbd-d175e14e40ab.jpg" style="width: 800px; height: 1422px;"/><br/>
<br/>
<br/>
 
										
								
						
						
						
						
						
						
						
						
						
						
					</div></body></html>', '불법 마약 근절 서울세관과 강남구보건소가 함께 합니다. 마약 밀반입 신고는 국번 없이 125.', '1168000000', 'https://www.gangnam.go.kr/upload/editor/2025/11/07/5b49eb87-6abe-4cc4-8a41-a3f6d11d6e3e.pdf', '2025-11-07 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076128/view.do?mid=ID05_040101', '2026학년도 대학수학능력시험 교통대책 안내', '08946af493b9b27ab69ea451d7b14d6f', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value=""/>
<img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/11/05/1ae21b23-ee93-4163-bf79-55dfbfbeefea.jpg" style="width: 992px; height: 1403px;"/>
</div></body></html>', '2026학년도 대학수학능력시험 교통대책 안내', '1168000000', 'https://www.gangnam.go.kr/upload/editor/2025/11/05/1ae21b23-ee93-4163-bf79-55dfbfbeefea.jpg', '2025-11-05 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076126/view.do?mid=ID05_040101', '안전신문고 서비스 재개에 따른 불법주정차 주민신고제 운영 안내', '9b51107ddbcee794c7d03db06281b4f6', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="국가정보자원관리원(이하 국정자원) 화재로 중단된 안전신문고 서비스가 11월 5일 이후로 재개됩니다.  이에 따른 강남구 신고대상 및 신고기한을 다음과 같이 운영하오니, 참고하여 주시기 바랍니다.   ○ 신고대상: 시스템 장애기간(9.24.~11.4.) 내 안전신문고 앱으로 촬영된 불법주정차 주민신고  ○ 신고기한: 안전신문고 서비스 재개일로부터 3일 이내(11.5.(수)~11.7.(금)) ※ 접수된 순으로 처리되며, 일시적 신고 집중으로 기존 민원 처리 기한 7일보다 늦어질 수 있음 "/>
<p>국가정보자원관리원(이하 국정자원) 화재로 중단된 안전신문고 서비스가 11월 5일 이후로 재개됩니다.<br/>
<br/>
이에 따른 강남구 신고대상 및 신고기한을 다음과 같이 운영하오니, 참고하여 주시기 바랍니다.<br/>
 </p>
<p>○ 신고대상: 시스템 장애기간(9.24.~11.4.) 내 ''안전신문고'' 앱으로 촬영된 불법주정차 주민신고 </p>
<p>○ 신고기한: <strong>안전신문고 서비스 재개일로부터 3일 이내(11.5.(수)~11.7.(금))</strong></p>
<p class="0"><span style="font-family:돋음;"><span style="letter-spacing:0pt">※ </span>접수된 순으로 처리되며<span lang="EN-US" style="letter-spacing:0pt">, </span>일시적 신고 집중으로 기존 민원 처리 기한 <span lang="EN-US" style="letter-spacing:0pt">7</span>일보다 늦어질 수 있음</span></p>
</div></body></html>', '국가정보자원관리원(이하 국정자원) 화재로 중단된 안전신문고 서비스가 11월 5일 이후로 재개됩니다. 이에 따른 강남구 신고대상 및 신고기한을 다음과 같이 운영하오니, 참고하여 주시기 바랍니다. ○ 신고대상: 시스템 장애기간(9.24.~11.4.) 내 ''안전신문고'' 앱으로 촬영된 불법주정차 주민신고 ○ 신고기한: 안전신문고 서비스 재개일로부터 3일 이내(11', '1168000000', NULL, '2025-11-04 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0),
((SELECT id FROM crawling_sites WHERE site_id = (SELECT id FROM source_sites WHERE name = '강남구청') AND (crawlsite_url LIKE '%B_000001%' OR crawlsite_url LIKE '%mid=FM040101%') LIMIT 1), 'http://www.gangnam.go.kr/board/B_000001/1076127/view.do?mid=ID05_040101', '리콜제품 공지', '810d76335c35fa69d4747badb0be61b9', '<html><body><div class="post-content">
<input id="content_main_text" type="hidden" value="2025년 정기 제4차 안전성조사에서 위해성이 확인된 리콜제품 목록입니다.  기타 문의사항이 있는 경우 국가기술표준원 제품시장관리과(043-870-5421~9) 또는 한국제품안전관리원(1670-4920)으로 전화주시기 바랍니다."/>
							
									
											2025년 정기 제4차 안전성조사에서 위해성이 확인된 리콜제품 목록입니다.<br/>
<br/>
기타 문의사항이 있는 경우 국가기술표준원 제품시장관리과(043-870-5421~9) 또는 한국제품안전관리원(1670-4920)으로 전화주시기 바랍니다.
										
								
						
						
						
						
						
						
						
						
						
						
					</div></body></html>', '2025년 정기 제4차 안전성조사에서 위해성이 확인된 리콜제품 목록입니다. 기타 문의사항이 있는 경우 국가기술표준원 제품시장관리과(043-870-5421~9) 또는 한국제품안전관리원(1670-4920)으로 전화주시기 바랍니다.', '1168000000', NULL, '2025-11-05 00:00:00+09', NULL, NULL, 'NOTICE', 'PUBLISHED', 0)
ON CONFLICT (origin_url) DO NOTHING;