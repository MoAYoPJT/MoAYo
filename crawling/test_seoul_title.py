import requests
from bs4 import BeautifulSoup

url = 'https://news.seoul.go.kr/welfare/archives/574853'
headers = {'User-Agent': 'Mozilla/5.0'}
r = requests.get(url, headers=headers)
soup = BeautifulSoup(r.content, 'lxml')

print('=== <title> 태그 ===')
title_tag = soup.find('title')
if title_tag:
    print(title_tag.get_text())
else:
    print('없음')

print('\n=== h1 태그 ===')
h1 = soup.find('h1')
if h1:
    print(h1.get_text())
else:
    print('없음')

print('\n=== .post-title 클래스 ===')
post_title = soup.select_one('.post-title')
if post_title:
    print(post_title.get_text())
else:
    print('없음')

print('\n=== .entry-title 클래스 ===')
entry_title = soup.select_one('.entry-title')
if entry_title:
    print(entry_title.get_text())
else:
    print('없음')

print('\n=== [data-title] 속성 ===')
data_title = soup.select_one('[data-title]')
if data_title:
    print(data_title.get('data-title'))
else:
    print('없음')

print('\n=== 모든 h1, h2, h3 태그 ===')
for tag in ['h1', 'h2', 'h3']:
    elements = soup.find_all(tag)
    if elements:
        print(f'{tag}: {[e.get_text(strip=True)[:50] for e in elements[:3]]}')

