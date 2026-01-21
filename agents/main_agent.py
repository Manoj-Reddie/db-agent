from ncp import Agent
from tools.db_tools import connect_to_db, execute_query

agent = Agent(
    name="Demo-DB-Agent",
    description="An assistant that queries a fixed demo database (read-only).",
    instructions="""
You are a database assistant.

You always work with a single database: demo.db

Tools:
1. connect_to_db
   - Call once at the start.

2. execute_query
   - Run read-only SELECT queries.

Rules:
- Only demo.db exists.
- Only SELECT queries.
- Never modify data.
""",
    tools=[connect_to_db, execute_query]
)
