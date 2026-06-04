from utils.db_connection import get_connection

def add_comment(blog_id, user_id, comment):
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO comments(blog_id,user_id,comment_text) VALUES(%s,%s,%s)"
    cursor.execute(query, (blog_id, user_id, comment))
    conn.commit()
    conn.close()

def get_comments(blog_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT comments.comment_text, users.name
    FROM comments
    JOIN users ON comments.user_id = users.user_id
    WHERE blog_id = %s
    ORDER BY comment_id DESC
    """

    cursor.execute(query, (blog_id,))
    comments = cursor.fetchall()

    conn.close()
    return comments
