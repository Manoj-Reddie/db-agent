from ncp import tool
import psycopg2
from db_state import DB_CONNECTION

POSTGRES_URL = "postgresql://neondb_owner:npg_H0deVzWDh4ui@ep-cold-bread-ah0a62ds-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"


@tool
def connect_to_db() -> dict:
    """
    Connect to Neon PostgreSQL database.
    """
    global DB_CONNECTION
    try:
        DB_CONNECTION = psycopg2.connect(POSTGRES_URL)
        return {
            "success": True,
            "message": "Connected to Neon PostgreSQL"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


@tool
def execute_query(query: str) -> dict:
    """
    Execute a read-only SELECT query on PostgreSQL.
    """
    global DB_CONNECTION

    if DB_CONNECTION is None:
        return {"success": False, "error": "Not connected to database"}

    if not query.strip().lower().startswith("select"):
        return {"success": False, "error": "Only SELECT queries are allowed"}

    try:
        cur = DB_CONNECTION.cursor()
        cur.execute(query)
        rows = cur.fetchall()

        # Convert tuples → dict using column names
        cols = [desc[0] for desc in cur.description]
        data = [dict(zip(cols, row)) for row in rows]

        return {
            "success": True,
            "row_count": len(data),
            "data": data
        }

    except Exception as e:
        return {"success": False, "error": str(e)}
