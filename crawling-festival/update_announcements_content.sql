BEGIN;

-- announcements 테이블의 content_text와 thumbnail_url 업데이트
-- origin_url을 기준으로 매칭하여 업데이트

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=655&&sc3=&key=4871
UPDATE announcements
SET content_text = '<html><body><div class="info_images"><img alt="힐링센터 관련" src="https://www.sd.go.kr/DATA_EDU/onlineRcept/2025110310374025069730187CDF7F2GF.png"/></div>
<img src="https://www.sd.go.kr/DATA_EDU/onlineRcept/2025110310374025069730187CDF7F2GF.png"/><br/>가족 모두가 함께하는 ＜토요 가족환경교육＞<br/>가족과 함께 환경을 배우고 재미있는 활동에 참여해 보세요!<br/><br/>▶참여대상: 5-10세 자녀를 동반한 여섯 가족(선착순)<br/><br/>▶교육일시: 2025. 11. 22.(토) 13:00 - 13:50<br/><br/>▶교육내용: 자투리 가죽으로 나만의 카드케이스 만들기<br/><br/>▶교육장소: 성동구 환경교육센터(성동구 자동차시장길 49, 서울새활용플라자 218호)<br/><br/>▶문의: 성동구청 기후에너지과 (02-2286-6356)<br/><br/>---------------------------------------------------------------------------------------------------------------------------<br/>*성동구 환경교육센터 체험교육 참여 후 서울새활용플라자 내 소재은행, 꿈꾸는 공장 등 다양한 시설도 자유롭게 관람하실 수 있습니다.<br/><br/>또한, 도보 2분 거리의 서울하수도과학관에서 자율 관람을 하시거나<br/><br/>14시 전시해설 프로그램(사전 신청 필요)참여도 가능합니다.<br/><br/>가족 환경교육과 함께 다양한 환경 체험의 기회도 즐겨보세요!</body></html>',
    thumbnail_url = 'https://www.sd.go.kr/DATA_EDU/onlineRcept/2025110310374025069730187CDF7F2GF.png'
WHERE LOWER(origin_url) LIKE '%progrmno=655%' AND LOWER(origin_url) LIKE '%sd.go.kr%';

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=654&&sc3=&key=4871
UPDATE announcements
SET content_text = '<html><body><div class="info_images"><img alt="힐링센터 관련" src="https://www.sd.go.kr/site/booking/images/main/썸네일_모집.png"/></div>
                                           		성동구에서는 다른 시군구에서 성동구로 전입해 처음 1인가구 독립 세대를 구성한 19~39세 청년을 대상으로 20만 원 한도 내 생필품 구매비를 지원하는 사업을 추진합니다. <br/>다음 하단의 내용을 꼼꼼하게 확인하시고, 신청해 주시기 바랍니다.<br/><br/>○ 신청기간: 2025. 2. 1.（토） ~ 2. 10.（월） * 매월 1~10일 신청（2월~11월）<br/>○ 지원대상: 19~39세 청년（1986. 1. 1. ~ 2006. 12. 31.） <br/>○ 지원자격: ①~③ 모두 충족<br/>① 거주기준: 2024. 1. 1. 이후 다른 시군구에서 성동구로 전입신고하여 성동구에 3개월 이상（신청일 기준） 주민등록을 두고 계속 거주 중인 자(주민등록등초본상/ 다른구에서 1인가구세대주인적 X)<br/>② 재산기준: 신청자 본인 무주택자<br/>③ 소득기준: 기준 중위소득 120% 이하<br/>（제외대상） 외국인, 재외국민, 거주지 단순 세대분리 가구, 타인명의로 임대차계약 한 경우, 주택소유자 및 임대인（임차건물 소유주）이 신청인의 가족관계증명서 상 부모님인 경우<br/>○ 지원내용: 20만 원 한도 생필품 구매실비（선구매, 후지원） * 생애 1회 가능<br/>- 지원품목은 식료품, 주방 욕실 주거용품, 소가구에 한정 * 구매품목 확인 가능한 지출증빙 필수<br/>○ 신청자격: 본인 또는 동일세대 가족구성원（법정대리인） 대리신청 가능<br/>○ 신청방법: 성동구청 홈페이지（https://www.sd.go.kr/main/index.do）, 회원가입 후 신청（온라인 접수）<br/>- 신청경로: 성동참여 ⇒ 행사 접수<br/>○ 제출서류: [필수] 7가지 서류 모두 첨부<br/>① 가족관계증명서（부모기준） ② 임대차계약서（계약서 없을 시, 입실확인서 및 임대사업자 등록증 사본 모두 제출）<br/>③ 지방세 세목별 미과세 증명서（2024년~2025년） * 전국단위, 재산세（주택）분<br/>④ 건강보험 자격확인（통보）서 ⑤ 건강보험 납부확인서 * 건강보험 관련 서류는 신청일 전월 발급분만 가능<br/>（건강보험 고지금액 조회 어려운 경우, 별도의 소득 증빙자료 요청할 수 있음）<br/>⑥ 생필품 구매 증빙서류（카드영수증, 현금영수증만 가능） * （불가） 계좌이체 확인증, 간이영수증, 세금계산서, 카드현금 이용 조회내역<br/>⑦ 통장사본<br/>○ 지급시기: 신청한 달의 25일경<br/><br/>※ 단, 본 사업 지원금 수령으로 국민기초생활 보장법에 따른 ＇수급자＇ 선정 및 자격 등에 영향을 줄 수 있음<br/><br/>☎ 문의: 성동구청 아동청년과 02-2286-5481</body></html>',
    thumbnail_url = 'https://www.sd.go.kr/site/booking/images/main/썸네일_모집.png'
WHERE LOWER(origin_url) LIKE '%progrmno=654%' AND LOWER(origin_url) LIKE '%sd.go.kr%';

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=653&&sc3=&key=4871
UPDATE announcements
SET content_text = '<html><body><div class="info_images"><img alt="힐링센터 관련" src="https://www.sd.go.kr/DATA_EDU/onlineRcept/202511050939222370GG76B096GFD61C8.jpg"/></div>
                                           		《2025년 도시재생 아카데미 집수리 교육과정 수강생 모집》<br/>ㅇ 모집기간: 2025. 10. 29.（수） ~ 11. 10.（월）<br/>ㅇ 모집인원: 총 24명(1반당12명) <br/>ㅇ 모집대상: 성동구민 및 성동구 생활권자<br/>ㅇ 교육기간<br/>  - 입문반(화): 11. 11. ~ 12. 2., 매주 화요일 14:00 ~ 17:00<br/>  - 초급반(목): 11. 13. ~ 12. 4., 매주 목요일 19:00 ~ 21:00<br/>ㅇ 교육장소: 성동 도시재생지원센터 4층 (주차불가)<br/>ㅇ 교육내용<br/>  - 입문반: 수전교체, LED 교체, 방문손잡이 수리 등<br/>  - 초급반: 인테리어 필름 시공, 데코타일 시공 등<br/>ㅇ 수 강 료: 20,000원(재료비 일부)<br/>ㅇ 문 의 처: 성동도시재생지원센터（☏02-2286-7792 )<br/>                블로그: https://blog.naver.com/seongsu_dong/224056119409<br/><br/>※ 유의사항 ※ <br/>ㅇ 신청완료 후 3일 이내 수업시간, 장소 안내 및 신청 확정 안내 연락 예정<br/>ㅇ 성수 도시재생 아카데미의 모든 강좌는 1인 1강좌만 수강 가능<br/>ㅇ 선착순 모집으로 원하시는 반 수강이 불가능하실 수 있습니다</body></html>',
    thumbnail_url = 'https://www.sd.go.kr/DATA_EDU/onlineRcept/202511050939222370GG76B096GFD61C8.jpg'
WHERE LOWER(origin_url) LIKE '%progrmno=653%' AND LOWER(origin_url) LIKE '%sd.go.kr%';

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=652&&sc3=&key=4871
UPDATE announcements
SET content_text = '<html><body><div class="info_images"><img alt="힐링센터 관련" src="https://www.sd.go.kr/DATA_EDU/onlineRcept/202511051431341134DD6GGE2EDBAD88G.jpg"/></div>
                                           		《2025년 도시재생 아카데미 드립커피 원데이클래스 수강생 모집》<br/>ㅇ 모집기간: 2025. 10. 29.（수） ~ 인원 마감 시<br/>ㅇ 모집인원: 총 60명(1반당10명) <br/>ㅇ 모집대상: 성동구민 및 성동구 생활권자<br/>ㅇ 교육기간: 2025. 11. 11.(화)~ 11. 27.(목), 매주 화·목 중 1일, 10:00 ~ 12:00<br/>ㅇ 교육장소: 성동 도시재생지원센터 4층 (주차불가)<br/>ㅇ 교육내용<br/>- 핸드드립 기초이론 및 시연<br/>- 핸드드립 실습 및 코칭<br/>ㅇ 수 강 료: 무료<br/>ㅇ 문 의 처: 성동도시재생지원센터（☏02-2286-7792 )<br/>                블로그: https://blog.naver.com/seongsu_dong/224056119409<br/><br/>※ 유의사항 ※ <br/>ㅇ 신청완료 후 3일 이내 수업시간, 장소 안내 및 신청 확정 안내 연락 예정<br/>ㅇ 성수 도시재생 아카데미의 모든 강좌는 1인 1강좌만 수강 가능<br/>ㅇ 선착순 모집으로 원하시는 반 수강이 불가능하실 수 있습니다</body></html>',
    thumbnail_url = 'https://www.sd.go.kr/DATA_EDU/onlineRcept/202511051431341134DD6GGE2EDBAD88G.jpg'
WHERE LOWER(origin_url) LIKE '%progrmno=652%' AND LOWER(origin_url) LIKE '%sd.go.kr%';

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=650&&sc3=&key=4871
UPDATE announcements
SET content_text = '<html><body><div class="info_images"><img alt="힐링센터 관련" src="https://www.sd.go.kr/DATA_EDU/onlineRcept/20251027134832747F43FB7AE1G86D60G.png"/><img alt="힐링센터 관련" src="https://www.sd.go.kr/DATA_EDU/onlineRcept/2025102713483275172ACB19B4ABA41F2.jpg"/></div>
                                           		2025년 성동구 청년 등 탈모 치료 지원사업 신청(2025. 11. 1.~11. 15.)<br/>★ 올해 마지막 신청 접수기간입니다. 2025. 11. 15. 이후 처방분은 내년에 신청해주십시오.<br/>★ 12월 첫째주 경 신청 결과를 문자로 안내해드립니다. <br/><br/>■ 성동구 청년 등 탈모 치료 지원 사업 안내<br/><br/>----------------------------------------<br/>＃[필독] 2024. 11. 30.이후 처방받은 내역부터 신청 가능합니다.<br/>----------------------------------------<br/><br/>성동구에서는 39세 이하 청년 등 구민에게 탈모 치료비를 지원하는 사업을 추진합니다. <br/>다음 하단의 내용을 확인하시고, 신청해 주시기 바랍니다.<br/><br/>○ 신청기간: 2025. 2. 1.(토) ~ 11. 30.(일) <br/>○ 지원대상: 39세 이하 성동구민(1986. 1. 1. 生 이후) <br/>- 성동구에 3개월 이상 주민등록을 두고 계속 거주 중인 자<br/>** 외국인은 지원대상 아님<br/>○ 지원내용: 경구용 약제비에 한정하여 지원(본인 구매금액의 80%씩), 1인당 연간 20만 원 한도<br/>○ 신청자격: 본인 또는 동일세대 가족구성원(법정대리인) 대리신청 가능<br/>○ 신청방법: 성동구청 홈페이지(https://www.sd.go.kr/main/index.do), 회원가입 후 신청(온라인 접수)<br/>- 신청경로: 성동참여 ⇒ 행사 접수<br/>○ 제출서류<br/>① ★진단서(또는 소견서, 병명코드 必) ② ★처방전<br/>③ ★약제비 영수증(약국에서 발급 또는 약 봉투에 기재) ④ 약 구매한 영수증 ⑤ 통장 사본<br/>(+) 대리 신청 시 관계 증빙 서류 필수 첨부(등본, 가족관계증명서)<br/><br/>○ 지급시기: 신청한 달의 다음달 중순<br/><br/>☎ 문의: 성동구청 아동청년과 02-2286-6634</body></html>',
    thumbnail_url = 'https://www.sd.go.kr/DATA_EDU/onlineRcept/20251027134832747F43FB7AE1G86D60G.png'
WHERE LOWER(origin_url) LIKE '%progrmno=650%' AND LOWER(origin_url) LIKE '%sd.go.kr%';

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=649&&sc3=&key=4871
UPDATE announcements
SET content_text = '<html><body><div class="info_images"><img alt="힐링센터 관련" src="https://www.sd.go.kr/site/booking/images/main/썸네일_모집.png"/></div>
                                           		성동구청 아동청년과에서는 과거와 현재, 미래를 잇는 놀이축제 ＜2025년 성동 상상 놀이한마당＞을 진행할 예정입니다. <br/>참여를 원하시는 구민께서는 아래 행사내용 및 일정을 참고하여 신청해 주시기 바랍니다 （문의 ☎2286-6631）<br/>※ 신청 접수 시, 참가자 이름, 성별, 생년월일은 참여 아동으로 작성 부탁드립니다. <br/><br/><br/>□ 행사개요<br/>- 일 시: 2025. 11. 16. （일） 12:30 ~ 17:00 <br/>- 신청회차: 11/16, 15:00 ~ 17:00 （2회차）<br/>- 접 수: 2025. 10. 27. （월） ~ 11. 12. （수）<br/>- 장 소: 성동구청 3층 대강당<br/>- 대 상: 사전접수 아동 120명<br/>- 행사내용: 다양한 미래기술（드론）과 전통놀이 등 총 6개 놀이체험존 운영 및 아동권리 및 아동학대예방 캠페인 <br/>- 참가비: 유료（1,000원, 현장결제）<br/><br/>★ 행사 시,  성동구인터넷방송국에서 촬영할 수 있으며,<br/>참여 신청 하시는 경우 초상권 정보 제공에 동의한 것으로 간주합니다.<br/>（초상권 제공에 미동의 시 참여가 불가하니, 동의하실 경우만 신청바랍니다.）</body></html>',
    thumbnail_url = 'https://www.sd.go.kr/site/booking/images/main/썸네일_모집.png'
WHERE LOWER(origin_url) LIKE '%progrmno=649%' AND LOWER(origin_url) LIKE '%sd.go.kr%';

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=648&&sc3=&key=4871
UPDATE announcements
SET content_text = '<html><body><div class="info_images"><img alt="힐링센터 관련" src="https://www.sd.go.kr/site/booking/images/main/썸네일_모집.png"/></div>
                                           		성동구청 아동청년과에서는 과거와 현재, 미래를 잇는 놀이축제 ＜2025년 성동 상상 놀이한마당＞을 진행할 예정입니다. <br/>참여를 원하시는 구민께서는 아래 행사내용 및 일정을 참고하여 신청해 주시기바랍니다. （문의 ☎2286-6631）<br/>※ 신청 접수 시, 참가자 이름, 성별, 생년월일은 참여 아동으로 작성 부탁드립니다. <br/><br/>□ 행사개요<br/>- 일 시: 2025. 11. 16. （일）, 12:30 ~ 17:00 <br/>- 접수기간: 2025. 10. 27.（월） ~ 11. 12. （수）<br/>- 신청회차: 11/16, 12:30 ~ 14:30 （1회차）<br/>- 장 소: 성동구청 3층 대강당<br/>- 대 상: 사전접수 아동（초등학생） 120명<br/>- 행사내용: 다양한 미래기술과 전통놀이 등 총 6개 놀이체험존 운영 및 아동권리 및 아동학대예방 캠페인<br/>- 참가비: 유료（1,000원）<br/><br/>★ 행사 시,  성동구인터넷방송국에서 촬영할 수 있으며,<br/>참여 신청 하시는 경우 초상권 정보 제공에 동의한 것으로 간주합니다.<br/>（초상권 제공에 미동의 시 참여가 불가하니, 동의하실 경우만 신청바랍니다.）</body></html>',
    thumbnail_url = 'https://www.sd.go.kr/site/booking/images/main/썸네일_모집.png'
WHERE LOWER(origin_url) LIKE '%progrmno=648%' AND LOWER(origin_url) LIKE '%sd.go.kr%';

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=647&&sc3=&key=4871
UPDATE announcements
SET content_text = '<html><body><div class="info_images"><img alt="힐링센터 관련" src="https://www.sd.go.kr/DATA_EDU/onlineRcept/202510231743261638CDDB47A88D6DD1C.jpg"/></div>
                                           		2025년 성동구 미취업 청년 응시료 지원 신청(11.1.~11.15.)<br/><br/>* 신청 후 마이페이지에서 접수 내역이 있는지 반드시 확인 부탁드립니다. 간혹 접수가 누락되는 경우가 있습니다. <br/>신청하면 자동으로 문자가 가는데 이는 정상적인 접수 여부와 상관없이 보내지는 문자이므로 꼭 마이페이지에서 확인 부탁드립니다!<br/>* 시험 응시 후 신청 바랍니다. 접수증 및 수험표로는 인정되지 않습니다.<br/>* 신청한 달 마지막주에 승인 혹은 반려 안내 문자 발송됩니다. 문자를 수신하지 않았다면 02-2286-5482로 연락 바랍니다. 접수상태와 무관하게 문자로 안내드립니다.<br/><br/><br/>* 중요: 올해 국민취업제도 및 서울시 청년수당 지급받은 분은 지원대상에서 제외됩니다.(사업 설계 시 보건복지부 협의사항)<br/>* 파일 첨부 시 주민등록번호 뒷자리 반드시 가리고 제출해주시기 바랍니다. 가리지 않을 경우 개인정보 필터링으로 자동 차단되어 제출이 불가합니다. <br/>* 한 개의 파일로 압축하여 제출해주시기 바랍니다.(알집,pdf 등) 5개 이상 파일 첨부 시 접수가 안 될 수 있습니다.<br/><br/>○ 신청기간: 매월 1일~15일<br/><br/>○ 지원대상: 신청일 기준 성동구 3개월 이상 거주 미취업 및 사업자 미등록 청년(2025년 기준 1986~2006년생)<br/>(주 30시간 이하 또는 3개월 이하 단기근로자 포함)<br/>- 2024년 12월 1일 이후 실시한 어학시험,한국사능력검정시험,국가기술자격시험,국가전문자격시험,국가공인민간자격시험 등 각종 자격시험에 응시한 자<br/><br/>○ 지원내용: 최대 10만원(생애 1회) 이내 응시료 지급<br/><br/>○ 지원방법: 신청자 명의 계좌로 응시료 실비 입금<br/><br/>○ 지원범위: 2024년 12월 1일 이후 실시한 어학시험, 국가기술자격시험, 국가전문자격시험, 국가공인 민간자격시험 등(경찰청 주관 운전면허 제외)<br/>자세한 내용은 붙임파일 참고<br/><br/>○ 신청방법: 온라인 신청(성동구청 홈페이지&gt;성동참여&gt;온라인 접수)<br/><br/>○ 제출서류: 공통: 1~6 *단기근로자일 경우 7.근로계약서 추가 제출 <br/>* 신청일 기준 한 달 이내 발급한 서류만 인정 *주민등록번호 반드시 가리고 제출,가리지 않을 경우 개인정보 필터링으로 자동 차단되어 제출 불가<br/>1. 주민등록표초본(최근 5년 주소변동 포함) <br/>2. 고용보험피보험자격이력내역서 (취업 여부 확인용)<br/>3. 사실증명 (사업자 등록여부 확인용)<br/>4. 자격시험 정보가 명시된 응시확인서 또는 성적표(접수증, 수험표 불인정, 시험 응시 후 신청 가능) <br/>5. 응시료 납부 확인서류(영수증) <br/>6. 본인명의 통장사본 <br/>7. 근로계약서 등 근로기간을 확인할 수 있는 서류(단기근로자일 경우만 제출)<br/><br/>* 중요: 파일 첨부 시 주민등록번호 뒷자리 반드시 가리고 제출해주시기 바랍니다. 가리지 않을 경우 개인정보 필터링으로 자동 차단되어 제출이 불가합니다. <br/><br/>첨부파일은 하나의 파일로 압축하여 제출하여 주시기 바랍니다.(알집,pdf 등)<br/>신청일 기준 한 달 이내 발급한 서류만 인정합니다. 1~6은 필수이며, 7은 해당자만 제출합니다.<br/><br/>1. 주민등록초본(최근 5년 주소변동 포함)<br/>2. 고용보험피보험자격이력내역서 <br/>3. 사실증명(사업자등록사실여부) <br/>4. 응시확인서 또은 성적표(인적사항 및 응시일 명시)<br/>5. 영수증<br/>6. 본인 명의 통장사본<br/>7. 근로계약서 등 근로시간을 확인할 수 있는 서류(해당자만)<br/><br/>&lt;온라인발급처&gt;<br/>* 주민등록초본-정부24<br/><br/>* 고용보험피보험자격이력내역서-고용산재보험토탈서비스(https://total.comwel.or.kr/)<br/>- ‘증명원 신청/발급’ 메뉴에서 ‘고용산재보험 자격 이력 내역서’으로 가기<br/>- 고용보험,상용으로 조회 후 ‘고용/산재보험 자격 이력 내역서’로 출력, 개별사업장 발급분 미인정<br/><br/>* 사실증명(사업자등록사실여부)-정부24, 국세청 홈택스<br/>- 홈택스 홈페이지&gt; 전체메뉴&gt; 증명,등록,신청&gt; 사실확인 후 발급 증명&gt; 사업자등록사실여부 메뉴에서 발급<br/>- 사실증명(납세증명분) 인정되지 않습니다. <br/>- 사업자등록 이력이 있는 분들은 사실확인 후 발급 증명&gt; 총사업자등록내역 으로 발급 받으시기 바랍니다.(총사업자등록내역은 국세청 홈택스에서만 발급 가능, 정부24 발급 불가)<br/><br/>보완이 필요할 경우 연락드리니 협조해주시기 바랍니다.<br/><br/><br/>- 온라인발급처: 주민등록표초본(정부24), 고용보험피보험자격이력내역서(고용산재보험토탈홈페이지), 사실증명(정부24, 국세청 홈택스)<br/><br/>○ 문의사항: 성동구청 아동청년과 02-2286-5482<br/><br/>처리결과는 신청한 달 마지막 주에 문자로 안내됩니다.<br/>신청 시 유의사항 및 구비서류 안내사항을 잘 읽어주시기 바랍니다.</body></html>',
    thumbnail_url = 'https://www.sd.go.kr/DATA_EDU/onlineRcept/202510231743261638CDDB47A88D6DD1C.jpg'
WHERE LOWER(origin_url) LIKE '%progrmno=647%' AND LOWER(origin_url) LIKE '%sd.go.kr%';

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=642&&sc3=&key=4871
UPDATE announcements
SET content_text = '<html><body><div class="info_images"><img alt="힐링센터 관련" src="https://www.sd.go.kr/site/booking/images/main/썸네일_모집.png"/></div>
                                           		2025년 활력충전! 액티브 시니어 건강걷기교육 신청 안내<br/><br/>자발적인 신체활동 참여를 활성화하고 건강자신감을 높이고자 다음과 같이 액티브 시니어 건강걷기교육을 운영합니다. 많은 참여 바랍니다.<br/><br/>1. 신청기간: 2025. 10. 10.(09:00~) ~ 11. 3.(~17:00)<br/>2. 신청방법: 성동구청 홈페이지-성동참여-온라인 접수-행사/접수(선착순, 대리신청 및 전화접수 가능)<br/>3. 참여대상: 성동구민 중 50세~60세, 선착순 40명(대기 10명)<br/>4. 교육일시: 2025. 11. 6.(목), 14:00~16:00<br/>5. 교육장소: 성동구청 3층 대강당<br/>6. 교육내용:<br/>  - 느리게 나이들기를 위한 바르게 걷기 및 걷기운동 효과를 높이는 방법 배워보기<br/>  - 중강도 빠르게 걷기 캠페인, 바르게 걷기 리플릿 등 자료 제공<br/><br/>※ 교육당일 편한 복장, 운동화 착용<br/>※ 온라인 및 전화 접수로 진행됩니다. 일정 확인 후 참석 가능한 경우에 신청해 주시기 바랍니다.<br/><br/>문의: 성동구보건소 돌봄건강과(02-2286-7857)</body></html>',
    thumbnail_url = 'https://www.sd.go.kr/site/booking/images/main/썸네일_모집.png'
WHERE LOWER(origin_url) LIKE '%progrmno=642%' AND LOWER(origin_url) LIKE '%sd.go.kr%';

-- origin_url: https://www.sd.go.kr/booking/bookingOnlineRcepDetail.do?progrmNo=621&&sc3=&key=4871
UPDATE announcements
SET content_text = '<html><body><div class="info_images"><img alt="힐링센터 관련" src="https://www.sd.go.kr/DATA_EDU/onlineRcept/20250828164220305DC79CFGE8G8D4FA9.jpg"/></div>
                                           		성동구청 교육지원과에서는 사회저명인사가 들려주는 삶의 지혜, 전문지식, 인생 동기부여 특강으로<br/>''2025년 하반기 성동명사특강’을 진행할 예정입니다. <br/>참여를 원하시는 구민께서는 아래 강사와 강의내용 및 일정을 참고하여 신청해 주시기 바랍니다（문의 ☎2286-5864）<br/><br/>□ 강의개요<br/>- 일 시: 2025. 11. 25.（화） 14:00 ~ 15:30 (90분간)<br/>- 접 수: 2025. 9. 17.(수) 09:00 ~ 선착순<br/>- 장 소: 성동구청 3층 대강당 <br/>- 대 상: 사전접수 성동구민 400명 <br/>- 강 사: 유현준（건축가） <br/>- 강의주제: 공간으로 읽는 대한민국<br/><br/>★ 강연 현장을 성동구인터넷방송국에서 촬영할 수 있으며, <br/>수강 신청 하시는 경우 초상권 정보 제공에 동의한 것으로 간주합니다.<br/>(초상권 제공에 미동의 시 수강이 불가하니, 동의하실 경우만 신청바랍니다.)<br/><br/>★ 구민대상 강좌로 성동구민 우선 입장이며, 좌석이 남을 경우 타 지역주민 입장이 가능합니다.<br/><br/>★ 현장에는 식음료 반입이 금지되니 유의하시기 바랍니다.</body></html>',
    thumbnail_url = 'https://www.sd.go.kr/DATA_EDU/onlineRcept/20250828164220305DC79CFGE8G8D4FA9.jpg'
WHERE LOWER(origin_url) LIKE '%progrmno=621%' AND LOWER(origin_url) LIKE '%sd.go.kr%';

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070928/view.do?mid=ID05_040103
UPDATE announcements
SET content_text = '<html><body><input id="content_main_text" type="hidden" value=""/>
<img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/10/30/3c46222e-5206-4a54-aac8-b910118b4825.jpg"/>
</body></html>',
    thumbnail_url = 'https://www.gangnam.go.kr/upload/editor/2025/10/30/3c46222e-5206-4a54-aac8-b910118b4825.jpg'
WHERE LOWER(origin_url) LIKE '%/1070928/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%';

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070926/view.do?mid=ID05_040103
UPDATE announcements
SET content_text = '<html><body><input id="content_main_text" type="hidden" value=""/>
<img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/10/24/6536ccb3-1c71-448f-ac17-1842f49468a3.jpeg" style="width: 593px; height: 842px;"/>
</body></html>',
    thumbnail_url = 'https://www.gangnam.go.kr/upload/editor/2025/10/24/6536ccb3-1c71-448f-ac17-1842f49468a3.jpeg'
WHERE LOWER(origin_url) LIKE '%/1070926/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%';

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070925/view.do?mid=ID05_040103
UPDATE announcements
SET content_text = '<html><body><input id="content_main_text" type="hidden" value=""/>
<img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/10/24/7d2721f2-67ea-4b7f-8a63-668cdf04152e.png" style="width: 1080px; height: 1679px;"/><img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/10/24/c5bade91-dc20-4547-be35-b27bccbd5152.png" style="width: 1080px; height: 1526px;"/>
</body></html>',
    thumbnail_url = 'https://www.gangnam.go.kr/upload/editor/2025/10/24/7d2721f2-67ea-4b7f-8a63-668cdf04152e.png'
WHERE LOWER(origin_url) LIKE '%/1070925/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%';

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070927/view.do?mid=ID05_040103
UPDATE announcements
SET content_text = '<html><body><input id="content_main_text" type="hidden" value=""/>
<img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/10/24/10bf3460-e544-43ec-8469-fc11852d3b1d.jpg" style="width: 593px; height: 830px;"/>
</body></html>',
    thumbnail_url = 'https://www.gangnam.go.kr/upload/editor/2025/10/24/10bf3460-e544-43ec-8469-fc11852d3b1d.jpg'
WHERE LOWER(origin_url) LIKE '%/1070927/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%';

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070924/view.do?mid=ID05_040103
UPDATE announcements
SET content_text = '<html><body><input id="content_main_text" type="hidden" value="2025하반기 테헤란밸리 고용노동대학 모집 "/>
<div style="text-align: center;"><img alt="2025하반기 테헤란밸리 고용노동대학 모집" src="https://www.gangnam.go.kr/upload/editor/2025/10/31/53dfbdc2-8340-4f7d-aa84-aba7e654ac18.png"/></div>
</body></html>',
    thumbnail_url = 'https://www.gangnam.go.kr/upload/editor/2025/10/31/53dfbdc2-8340-4f7d-aa84-aba7e654ac18.png'
WHERE LOWER(origin_url) LIKE '%/1070924/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%';

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070923/view.do?mid=ID05_040103
UPDATE announcements
SET content_text = '<html><body><input id="content_main_text" type="hidden" value="[제13회 강남구민화합축제 개최 안내]  - 일       시 : 2025.10.18.(토) 9:00 ~ 14:00 - 장       소 : 수도전기공업고등학교 운동장 - 경기종목 : 단체줄넘기, 대형 바톤 릴레이경기, O.X 퀴즈게임, 오재미농구, 풍선 높이 쌓기 - 부대시설 : 의료지원존, 세무상담존, 이벤트체험존(인생네컷, 페이스페인팅, 핸드폰 꾸미기 체험 등) - 참석대상 : 강남구민 모두  많은 참여 부탁드립니다. 포스터.png  "/>
<strong>[제13회 강남구민화합축제 개최 안내]</strong><br/>
<br/>
<strong>- 일       시 : 2025.10.18.(토) 9:00 ~ 14:00<br/>
- 장       소 : 수도전기공업고등학교 운동장<br/>
- 경기종목 : 단체줄넘기, 대형 바톤 릴레이경기, O.X 퀴즈게임, 오재미농구, 풍선 높이 쌓기<br/>
- 부대시설 : 의료지원존, 세무상담존, 이벤트체험존(인생네컷, 페이스페인팅, 핸드폰 꾸미기 체험 등)<br/>
- 참석대상 : 강남구민 모두<br/>
<br/>
많은 참여 부탁드립니다.</strong><br/>
<img alt="포스터.png" src="https://www.gangnam.go.kr/upload/portal/bbs/2025/10/01/468a1a6d-3c0d-49c7-8f67-361fe63658de.png"/><br/>
 
										
								
						
						
						
						
						
						
						
						
						
						
					</body></html>',
    thumbnail_url = 'https://www.gangnam.go.kr/upload/portal/bbs/2025/10/01/468a1a6d-3c0d-49c7-8f67-361fe63658de.png'
WHERE LOWER(origin_url) LIKE '%/1070923/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%';

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070922/view.do?mid=ID05_040103
UPDATE announcements
SET content_text = '<html><body><input id="content_main_text" type="hidden" url="" value="다양한 보건사업 홍보 및 체험행사를 통한, 긍정적인 건강생활습관 중요성에 대한 인식 함양과 건강한 강남 도시 분위기 조성  - 행 사 명: 강남구보건소와 함께하는 "/>
<span style="font-size:16px;">다양한 보건사업 홍보 및 체험행사를 통한, 긍정적인 건강생활습관 중요성에 대한 인식 함양과 건강한 강남 도시 분위기 조성<br/>
<br/>
- 행 사 명: </span><span style="font-size:20px;"><span style="color:#c0392b;"><strong>강남구보건소와 함께하는 "양재천 걷자!" 건강 페스티벌</strong></span></span><br/>
<span style="font-size:16px;">- 일      시: 2025년 10월 25일(토), 07:50~13:30(본 시간 내 완주, 사전혈당검사 11시 이후 불가!, 사후혈당만 가능!)<br/>
- 장      소: 영동3교~양재천,탄천합수부 양방향 구간<br/>
       *집결지: 양재천 영동5교 남단 다리 밑 광장(개포동역 2, 3번 출구 방향)<br/>
- 사전신청(혈당 전,후 비교 희망자): 2025년 10월 01일(수) 부터 24일(금)까지 아래 URL 통해 신청 *500명 제한<br/>
       *URL: <a href="https://forms.gle/rQXNiCnLzhFuBF3U9"><span style="color:#c0392b;"><strong>https://forms.gle/rQXNiCnLzhFuBF3U9</strong></span></a> (신청폼)<br/>
       *혈당 전,후 비교 비희망자는 "현장참여" 단, 일부 인센티브 수령 불가<br/>
       *<u><em>6km 약 10,000보를 걷는 코스이므로, 식사를 하고 참여해주시기 바래요! 공복 운동 시, 저혈당 위험성이 있어요!!</em></u><br/>
- 참여과정: (행사당일) 인식표 및 안내표 수령 &gt; 아카펠라 공연관람 &gt; 주의사항 및 인사말 안내 &gt; 사전혈당측정 &gt; 지정구간걷기, 건강부스 및 이벤트 체험 &gt; 사후혈당측정 &gt; 인센티브 수령(사전신청인원 중, 구간6개 스티커 수집 완료자)<br/>
- 문의사항: 지역보건신체활동 활성화 사업 담당자 ☏02-3423-7116</span><br/>
<br/>
<br/>
 
										
								
						
						
						
						
						
						
						
						
						
						
					</body></html>',
    thumbnail_url = NULL
WHERE LOWER(origin_url) LIKE '%/1070922/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%';

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070921/view.do?mid=ID05_040103
UPDATE announcements
SET content_text = '<html><body><input id="content_main_text" type="hidden" value=" "/>
<p><img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/09/30/71a8753b-15c7-495f-888d-650d502d5747.jpg" style="width: 700px; height: 990px;"/></p>
</body></html>',
    thumbnail_url = 'https://www.gangnam.go.kr/upload/editor/2025/09/30/71a8753b-15c7-495f-888d-650d502d5747.jpg'
WHERE LOWER(origin_url) LIKE '%/1070921/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%';

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070919/view.do?mid=ID05_040103
UPDATE announcements
SET content_text = '<html><body><input id="content_main_text" type="hidden" value=" "/>
<div style="text-align: center;"><img alt="" src="https://www.gangnam.go.kr/upload/editor/2025/09/17/90729bc0-5bf6-49f3-834c-9a2677b255b2.png"/></div>
</body></html>',
    thumbnail_url = 'https://www.gangnam.go.kr/upload/editor/2025/09/17/90729bc0-5bf6-49f3-834c-9a2677b255b2.png'
WHERE LOWER(origin_url) LIKE '%/1070919/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%';

-- origin_url: https://www.gangnam.go.kr/board/B_000045/1070918/view.do?mid=ID05_040103
UPDATE announcements
SET content_text = '<html><body><input id="content_main_text" type="hidden" value="K-가곡 슈퍼스타 "/>
<div class="hwp_editor_board_content" data-hjsonver="1.0" data-jsonlen="11907" id="hwpEditorBoardContent" style="text-align: center;"><img alt="K-가곡 슈퍼스타" src="https://www.gangnam.go.kr/upload/editor/2025/09/17/5112477f-3d12-4ac0-8406-7a7b60f2d516.jpg"/></div>
</body></html>',
    thumbnail_url = 'https://www.gangnam.go.kr/upload/editor/2025/09/17/5112477f-3d12-4ac0-8406-7a7b60f2d516.jpg'
WHERE LOWER(origin_url) LIKE '%/1070918/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%';

COMMIT;
