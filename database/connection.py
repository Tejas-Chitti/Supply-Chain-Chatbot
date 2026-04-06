import mysql.connector
from mysql.connector import Error
import streamlit as st
from config import DB_CONFIG


def get_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        st.error(f"Database connection failed: {e}")
        return None


def execute_query(sql: str) -> tuple[list[dict], list[str]] | tuple[None, None]:
    conn = get_connection()
    if conn is None:
        return None, None
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql)
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description] if cursor.description else []
        return rows, columns
    except Error as e:
        st.error(f"Query execution error: {e}")
        return None, None
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


def run_schema_setup():
    import os
    conn = get_connection()
    if conn is None:
        return False
    try:
        cursor = conn.cursor()
        schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
        seed_path = os.path.join(os.path.dirname(__file__), "seed_data.sql")
        for path in (schema_path, seed_path):
            with open(path, "r") as f:
                sql = f.read()
            for statement in sql.split(";"):
                stmt = statement.strip()
                if stmt:
                    cursor.execute(stmt)
        conn.commit()
        return True
    except Error as e:
        st.error(f"Schema setup failed: {e}")
        return False
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
