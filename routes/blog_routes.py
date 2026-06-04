from flask import Blueprint, render_template, request, session, redirect
from models.blog_model import delete_blog, get_user_blogs, update_blog
from models.blog_model import create_blog, get_all_blogs
from models.comment_model import get_comments
from utils.db_connection import get_connection
from models.blog_model import get_blog_by_id, update_blog

blog_bp = Blueprint('blog', __name__)

@blog_bp.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect("/")

    user_id = session["user_id"]

    blogs = get_user_blogs(user_id)

    return render_template("dashboard.html", blogs=blogs)

@blog_bp.route("/create_blog", methods=["GET","POST"])
def create_blog_page():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        create_blog(session["user_id"], title, content)
        return redirect("/dashboard")
    return render_template("create_blog.html")

def get_user_blogs(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT blog_id, title, content
    FROM blogs
    WHERE user_id = %s
    ORDER BY blog_id DESC
    """

    cursor.execute(query, (user_id,))
    blogs = cursor.fetchall()

    conn.close()
    return blogs

@blog_bp.route("/delete_blog/<int:blog_id>")
def delete_blog_route(blog_id):
    if "user_id" not in session:
        return redirect("/")

    delete_blog(blog_id)
    return redirect("/dashboard")

@blog_bp.route("/edit_blog/<int:blog_id>", methods=["GET","POST"])
def edit_blog(blog_id):

    if "user_id" not in session:
        return redirect("/")

    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]

        update_blog(blog_id, title, content)

        return redirect("/dashboard")

    blog = get_blog_by_id(blog_id)

    return render_template("edit_blog.html", blog=blog)

    return render_template("edit_blog.html", blog_id=blog_id)

