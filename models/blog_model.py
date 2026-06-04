from utils.db_connection import get_connection

def create_blog(user_id, title, content):
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO blogs(user_id,title,content) VALUES(%s,%s,%s)"
    cursor.execute(query, (user_id, title, content))
    conn.commit()
    conn.close()

def get_all_blogs():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT blogs.blog_id, blogs.title, blogs.content,
           users.name
    FROM blogs
    JOIN users ON blogs.user_id = users.user_id
    ORDER BY blogs.blog_id DESC
    """

    cursor.execute(query)
    blogs = cursor.fetchall()

    conn.close()
    return blogs

def get_user_blogs(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM blogs WHERE user_id=%s"
    cursor.execute(query,(user_id,))

    blogs = cursor.fetchall()

    conn.close()
    return blogs

def update_blog(blog_id, title, content):
    conn = get_connection()
    cursor = conn.cursor()

    query = "UPDATE blogs SET title=%s, content=%s WHERE blog_id=%s"
    cursor.execute(query, (title, content, blog_id))

    conn.commit()
    conn.close()

def delete_blog(blog_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = "DELETE FROM blogs WHERE blog_id=%s"
    cursor.execute(query, (blog_id,))

    conn.commit()
    conn.close()

def get_blog_by_id(blog_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM blogs WHERE blog_id = %s"
    cursor.execute(query, (blog_id,))

    blog = cursor.fetchone()

    conn.close()

    return blog

def update_blog(blog_id, title, content):

    conn = get_connection()
    cursor = conn.cursor()

    query = "UPDATE blogs SET title=%s, content=%s WHERE blog_id=%s"

    cursor.execute(query,(title,content,blog_id))

    conn.commit()
    conn.close()