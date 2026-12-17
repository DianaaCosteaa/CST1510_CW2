from pathlib import Path

import pandas as pd


PATH = Path(__file__).resolve().parent.parent / "DATA" / "raw.csv"


def load_data(conn):
    """Load data from raw.csv into the database."""
    df = pd.read_csv(PATH)
    df.to_sql("records", conn, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into the database.")


def get_all_records(conn):
    """Return all records with their SQLite row IDs."""
    return pd.read_sql_query("SELECT rowid AS row_id, * FROM records", conn)


def get_columns(conn):
    """Return the dataset column names."""
    return [column[1] for column in conn.execute("PRAGMA table_info(records)")]


def count_records(conn):
    """Return the total number of records."""
    return conn.execute("SELECT COUNT(*) FROM records").fetchone()[0]


def _sql_column(conn, column):
    """Validate and quote a column name for use in SQL."""
    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")
    return '"' + column.replace('"', '""') + '"'


def search_records(conn, column, text):
    """Return rows where the selected column contains the search text."""
    column_sql = _sql_column(conn, column)
    query = (
        "SELECT rowid AS row_id, * FROM records "
        f"WHERE INSTR(LOWER(CAST({column_sql} AS TEXT)), LOWER(?)) > 0"
    )
    return pd.read_sql_query(query, conn, params=(text,))


def add_record(conn, values):
    """Insert a row from a dictionary of column names and values."""
    columns = ", ".join(_sql_column(conn, column) for column in values)
    placeholders = ", ".join("?" for column in values)
    conn.execute(
        f"INSERT INTO records ({columns}) VALUES ({placeholders})",
        tuple(values.values()),
    )
    conn.commit()


def update_record(conn, row_id, column, value):
    """Update one value and return whether the row was found."""
    column_sql = _sql_column(conn, column)
    cursor = conn.execute(
        f"UPDATE records SET {column_sql} = ? WHERE rowid = ?",
        (value, row_id),
    )
    conn.commit()
    return cursor.rowcount > 0


def delete_record(conn, row_id):
    """Delete one row and return whether the row was found."""
    cursor = conn.execute("DELETE FROM records WHERE rowid = ?", (row_id,))
    conn.commit()
    return cursor.rowcount > 0