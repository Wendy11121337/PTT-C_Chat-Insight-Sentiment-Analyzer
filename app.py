from flask import Flask, render_template, request
import sqlite3
from ptt import crawl_ptt

app=Flask(__name__)

DB_NAME="ptt.db"

def init_db():
    conn=sqlite3.connect(DB_NAME)
    c=conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            board TEXT,
            title TEXT,
            author TEXT,
            date TEXT,
            link TEXT UNIQUE,
            sentiment TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    data=[]
    order = request.form.get("order")
    if request.method=="POST":
        subtopic=request.form.get("subtopic")
        keyword=request.form.get("keyword")
        pages=int(request.form.get("pages"))
        sentiment=request.form.get("sentiment")

        posts=crawl_ptt(board="C_Chat", pages=pages, keyword=keyword, subtopic=subtopic, sentiment=sentiment)

        conn=sqlite3.connect(DB_NAME)
        c=conn.cursor()
        for a in posts:
            c.execute("INSERT OR IGNORE INTO posts (board, title, author, date, link, sentiment) VALUES (?, ?, ?, ?, ?, ?)",
                      ("C_Chat", a["title"], a["author"], a["date"], a["link"], a["sentiment"]))
        conn.commit()
        conn.close()

        data=posts

        if order == "sentiment":
            data.sort(key=lambda x: x["sentiment"])
        else:
            data.sort(key=lambda x: x["date"], reverse=True)

        stats = {
            "正面": sum(1 for p in data if p["sentiment"] == "正面"),
            "負面": sum(1 for p in data if p["sentiment"] == "負面"),
            "中立": sum(1 for p in data if p["sentiment"] == "中立"),
            }
        
        return render_template("index.html", data=data, stats=stats)

    return render_template("index.html", data=data)


if __name__ == "__main__":
    app.run(debug=True)
