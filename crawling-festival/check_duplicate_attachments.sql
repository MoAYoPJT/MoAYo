-- 중복 확인 쿼리
-- 이미 존재하는 attachments 확인

SELECT 
    announcement_id,
    file_url,
    file_name,
    COUNT(*) as count
FROM attachments
WHERE file_url IN (
    'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=304050&bbsNo=183&nttNo=353384',
    'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303978&bbsNo=183&nttNo=353369',
    'https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=303979&bbsNo=183&nttNo=353369'
)
GROUP BY announcement_id, file_url, file_name
HAVING COUNT(*) > 0;

