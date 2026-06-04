from utils.db_connection import get_connection

def register_user(name, email, password):
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO users(name,email,password) VALUES(%s,%s,%s)"
    cursor.execute(query, (name, email, password))
    conn.commit()
    conn.close()

def login_user(email, password):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM users WHERE email=%s AND password=%s"
    cursor.execute(query, (email, password))

    user = cursor.fetchone()
    conn.close()
    return user

def get_user_by_id(user_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT user_id, name, email FROM users WHERE user_id=%s"
    cursor.execute(query,(user_id,))

    user = cursor.fetchone()

    conn.close()

    return user