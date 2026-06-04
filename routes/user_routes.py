from models.blog_model import get_all_blogs
from flask import Blueprint, render_template, request, redirect, session, flash
from models.user_model import register_user, login_user
from models.comment_model import get_comments
from models.user_model import get_user_by_id

user_bp = Blueprint('user', __name__)

@user_bp.route("/")
def index():
    return render_template("login.html")

@user_bp.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        register_user(name,email,password)
        return redirect("/login")
    return render_template("register.html")

@user_bp.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip()
        password = request.form["password"].strip()

        user = login_user(email, password)

        if user:
            session["user_id"] = user["user_id"]
            return redirect("/home")
        else:
            flash("Invalid email or password")

    return render_template("login.html")

@user_bp.route("/home")
def home():
    if "user_id" not in session:
        return redirect("/")

    blogs = get_all_blogs()

    for blog in blogs:
        blog["comments"] = get_comments(blog["blog_id"])

    return render_template("index.html", blogs=blogs)

@user_bp.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect("/")

    user_id = session["user_id"]

    user = get_user_by_id(user_id)

    return render_template("profile.html", user=user)

@user_bp.route("/logout")
def logout():
    session.clear()
    return redirect("/")

