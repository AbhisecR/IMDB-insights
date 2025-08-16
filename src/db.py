import sqlite3
from pathlib import Path

def get_db_path():
    instance_dir = Path(__file__).resolve().parent.parent / "instance"
    instance_dir.mkdir(parents=True, exist_ok=True)
    return instance_dir / "imdb.db"

def connect():
    return sqlite3.connect(get_db_path())

def exec_script(sql_text: str):
    with connect() as conn:
        conn.executescript(sql_text)
        conn.commit()

def query_df(sql: str):
    import pandas as pd
    with connect() as conn:
        return pd.read_sql_query(sql, conn)
