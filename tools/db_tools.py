from ncp import tool
import sqlite3
from db_state import DB_CONNECTION


@tool
def connect_to_db() -> dict:
    """
    Connect ONLY to the demo database.
    """
    global DB_CONNECTION
    try:
        DB_CONNECTION = sqlite3.connect("demo.db")
        DB_CONNECTION.row_factory = sqlite3.Row

        return {
            "success": True,
            "message": "Connected to demo.db"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@tool
def execute_query(query: str) -> dict:
    """
    Execute a read-only SELECT query.
    """
    global DB_CONNECTION

    if DB_CONNECTION is None:
        return {
            "success": False,
            "error": "Not connected to demo.db"
        }

    if not query.strip().lower().startswith("select"):
        return {
            "success": False,
            "error": "Only SELECT queries are allowed"
        }

    try:
        cur = DB_CONNECTION.cursor()
        cur.execute(query)
        rows = cur.fetchall()

        results = [dict(row) for row in rows]

        return {
            "success": True,
            "row_count": len(results),
            "data": results
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

