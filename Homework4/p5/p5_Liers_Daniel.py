import csv
import os
from datetime import datetime

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = "cop4045-comment-board-local-demo"

comments_file = os.path.join(os.path.dirname(__file__), "comments.csv")


def load_comments():
    try:
        with open(comments_file, "r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        return []


@app.route("/", methods=["GET", "POST"])
def index():
    username = session.get("username", "")
    hashtags = ""
    comment = ""
    error = ""

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        hashtags = request.form.get("hashtags", "").strip()
        comment = request.form.get("comment", "").strip()

        if username and comment:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(comments_file, "a", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                if file.tell() == 0:
                    writer.writerow(["timestamp", "username", "hashtags", "comment"])
                writer.writerow([timestamp, username, hashtags, comment])

            session["username"] = username
            return redirect(url_for("index"))

        error = "Enter a username and a comment."

    return render_template(
        "index.html",
        username=username,
        hashtags=hashtags,
        comment=comment,
        error=error,
        comments=load_comments(),
    )


@app.route("/search")
def search():
    search_text = request.args.get("search_text", "").strip()
    author = request.args.get("author", "").strip()
    search_words = search_text.lower().split()
    author_text = author.lower()
    matches = []

    for entry in load_comments():
        if author_text not in entry["username"].lower():
            continue

        searchable_text = (entry["comment"] + " " + entry["hashtags"]).lower()
        words_match = True
        for word in search_words:
            if word not in searchable_text:
                words_match = False
                break

        if words_match:
            matches.append(entry)

    return render_template(
        "search.html", search_text=search_text, author=author, comments=matches
    )
  
if __name__ == "__main__":
    app.run(debug=True)