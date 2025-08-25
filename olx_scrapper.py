import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv, time

url='https://www.olx.in/items/q-car-cover'
headers={'user-agent':'Mozilla/5.0'}
output_file='output.csv'
pages=5

def fetch_ads(page):
    u=url if page==1 else f'{url}?page={page}'
    r=requests.get(u,headers=headers,timeout=30)
    if r.status_code!=200:return[]
    soup=BeautifulSoup(r.text,'html.parser')
    links=soup.select('a[href*="/item/"], a[href*="/ad/"]')
    ads=[]
    for l in links:
        href=l.get('href')
        if not href:continue
        full=urljoin(url,href)
        title=l.get('title') or l.get_text(strip=True)
        if title:ads.append((title,full))
    return ads

def main():
    seen=set()
    all_ads=[]
    for p in range(1,pages+1):
        for title,u in fetch_ads(p):
            if u not in seen:
                seen.add(u)
                all_ads.append([title,u])
        time.sleep(1)
    with open(output_file,'w',newline='',encoding='utf-8') as f:
        csv.writer(f).writerows([['Title','URL']]+all_ads)

if __name__=="__main__":
    main()
