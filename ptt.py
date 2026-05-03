import requests
from bs4 import BeautifulSoup
import time

def analyze_sentiment(text):
    positive_words = ["喜歡", "讚", "好玩", "推", "成功", "愛", "開心","好看"]
    negative_words = ["爛", "氣", "討厭", "失望", "難玩","無聊","難看","不好看","不好玩"]

    score = 0
    for w in positive_words:
        if w in text:
            score += 1
    for w in negative_words:
        if w in text:
            score -= 1

    if score > 0:
        return "正面"
    elif score < 0:
        return "負面"
    else:
        return "中立"


def crawl_ptt(board="C_Chat", pages=1, keyword=None, subtopic=None, sentiment=None):
    session=requests.Session()
    session.post("https://www.ptt.cc/ask/over18", data={"from": f"/bbs/{board}/index.html", "yes": "yes"})

    url=f"https://www.ptt.cc/bbs/{board}/index.html"
    results=[]
    headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    for i in range(pages):
        try:
            res = session.get(url, headers=headers, timeout=10)
        except requests.exceptions.RequestException as e:
            print("連線失敗：", e)
            break

        res.encoding=res.apparent_encoding
        soup=BeautifulSoup(res.text, "html.parser")
        posts=soup.select('.r-ent')
        
        paging=soup.select('.btn-group.btn-group-paging a')
        last_url="https://www.ptt.cc" + paging[1]['href']
        url=last_url

        time.sleep(1.5)

        for post in posts:
            author=post.select_one('.author')
            if author:
                authors=author.text.strip()
            else:
                authors='無作者'
            title=post.select_one('.title a')
            if title:
                titles=title.text.strip()
                link="https://www.ptt.cc" + title["href"]
                sentiment = analyze_sentiment(titles)
            else:
                titles='本文章已刪除'
                href=''
                sentiment='無'
            date=post.select_one('.date')
            if date:
                dates=date.text.strip()
            else:
                dates='無日期'
            
            # 關鍵字過濾（若指定）
            if subtopic or keyword:
                keywords = keyword.split(" ")
                if not ((subtopic and subtopic in titles) or any(k.strip() in titles for k in keywords if k.strip())):
                    continue

            results.append({
                "title": titles,
                "author": authors,
                "date": dates,
                "link": link,
                "sentiment":sentiment,
            })
    return results
