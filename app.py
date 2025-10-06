from flask import Flask, render_template
import requests

app = Flask(__name__)

API_URL = "https://jsonplaceholder.typicode.com/posts"

@app.route("/")
def home():
    response = requests.get(API_URL)
    posts = response.json()
    return render_template("index.html", posts=posts)

@app.route("/post/<int:post_id>")
def detalhes(post_id):
    response = requests.get(f"{API_URL}/{post_id}")
    post = response.json()
    return render_template("detalhes.html", post=post)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000, debug=True)
