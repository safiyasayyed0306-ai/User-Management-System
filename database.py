from database import connect_db


# Check if username already exists
def username_exists(username):

    conn = connect_db()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username=%s",
        (username,)
    )

    user = cur.fetchone()

    conn.close()

    return user


# Signup function
def signup(username, password):

    conn = connect_db()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO users(username,password) VALUES(%s,%s)",
        (username, password)
    )

    conn.commit()
    conn.close()


# Login function
def login(username, password):

    conn = connect_db()
    cur = conn.cursor()

    cur.execute(
        "SELECT password FROM users WHERE username=%s",
        (username,)
    )

    user = cur.fetchone()

    conn.close()

    if user is None:
        return "no_user"

    if user[0] != password:
        return "wrong_password"

    return "success"