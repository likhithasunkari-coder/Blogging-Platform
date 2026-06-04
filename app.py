from flask import Flask
from routes.user_routes import user_bp
from routes.blog_routes import blog_bp
from routes.comment_routes import comment_bp

app = Flask(__name__)
app.secret_key = "secretkey"

app.register_blueprint(user_bp)
app.register_blueprint(blog_bp)
app.register_blueprint(comment_bp)

if __name__ == "__main__":
    app.run(debug=True)