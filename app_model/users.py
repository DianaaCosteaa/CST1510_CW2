import sqlite3
import bcrypt

def generate_hash(password):
    """Turn a password into a bcrypt hash (returned as text)."""
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def add_user(conn, user_name, password):
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)",(user_name, generate_hash (password))) 
    conn.commit()

    
def register_user(conn, username, password):
    """Add a new user. Returns (True or False, a message)."""
    username = username.strip()
    if username == "" or "," in username:
        return False, "Username cannot be empty or contain a comma."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    if get_user(conn, username) is not None:
        return False, "That username is already taken."
    

    add_user(conn, username, password) #Add user to the database
    return True, "Registered. You can log in now."


def get_user(conn, username):
    """Retrive a user from the databese by name."""
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE username = ? COLLATE NOCASE",
        (username,),
    )
    return cursor.fetchone()

def login_user(conn, username, password):
    """Check a username and password. Returns (True or False, a message)."""
    user = get_user(conn, username.strip())

    if user is None:
        return False, "Wrong username or password."

    stored_hash = user[2]
    if is_valid_hash(password, stored_hash):
        return True, "Welcome back!"

    return False, "Wrong username or password."



