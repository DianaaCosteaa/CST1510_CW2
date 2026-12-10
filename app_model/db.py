import sqlite3 

from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"

def connect_db(db_path=DB_PATH):
    """Connect to the SQlite database."""
    conn = sqlite3.connect(db_path)
    return conn

connect_database = connect_db