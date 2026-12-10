import sqlite3
import sqlparse
import pandas as pd

DB_PATH = "company_ops.db"

def get_db_schema():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT sql FROM sqlite_master WHERE type='table';")
    schemas = [row[0] for row in cursor.fetchall() if row[0]]
    conn.close()
    return "\n".join(schemas)

def is_safe_query(sql_query):
    parsed = sqlparse.parse(sql_query)
    for statement in parsed:
        if statement.get_type() != 'SELECT':
            return False
    return True

def execute_safe_sql(sql_query):
    if not is_safe_query(sql_query):
        raise PermissionError("SECURITY ALERT: Only SELECT queries are allowed!")
    
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(sql_query, conn)
    conn.close()
    return df
