from flask import Blueprint, request, session, redirect
from models.comment_model import add_comment

comment_bp = Blueprint('comment', __name__)

@comment_bp.route("/add_comment", methods=["POST"])
def add_comment_route():
    blog_id = request.form["blog_id"]
    comment = request.form["comment"]

    add_comment(blog_id, session["user_id"], comment)

    return redirect("/home")