from flask import render_template, Flask, abort, flash, redirect, url_for, request
import sqlite3

app = Flask(__name__)
app.config["SECRET_KEY"] = "muy_secreto"

def get_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

def get_post(post_id):
    conn = get_connection()
    post = conn.execute('SELECT * FROM posts WHERE id = ?', (post_id,)).fetchone()
    conn.close()
    if post is None:
        abort(404)
    return post

@app.route("/")
def index():
    conn = get_connection()
    posts = conn.execute("SELECT * FROM posts").fetchall()
    conn.close()
    return render_template("index.html", posts = posts)

@app.route("/<int:post_id>")
def post_detail(post_id):
    post = get_post(post_id)
    return render_template("post.html", post = post)

@app.route("/create", methods=("GET","POST"))
def create():
    if request.method == 'POST':
        title = request.form["title"]
        content = request.form['content']

        if not title:
            flash("Title is required!")
        else:
            conn = get_connection()
            conn.execute("INSERT INTO posts (title, content) VALUES (?,?)",(title, content))
            conn.commit()
            conn.close()
            return redirect(url_for("index"))
    return render_template('create.html')

@app.route("/<int:id>/edit", methods =("GET","POST"))
def edit(id):
    post = get_post(id)

    if request.method == 'POST':
        title = request.form["title"]
        content = request.form["content"]

        if not title:
            flash("Title is required!")
        else:
            conn = get_connection()
            conn.execute("UPDATE posts SET title = ?, content=? WHERE id = ?",(title, content,id))
            conn.commit()
            conn.close()
            return redirect(url_for('index'))
    return render_template('edit.html', post = post)

if __name__ == '__main__':
    app.run()
