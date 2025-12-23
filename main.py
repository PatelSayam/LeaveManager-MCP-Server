from mcp.server.fastmcp import FastMCP
from snowflake_client import SnowflakeClient
from logger_config import logger

logger.info("Starting Leave Manager MCP Server")

# Create MCP server
mcp = FastMCP("leave-manager")

# Initialize DB client
# db = SnowflakeClient()
db = None

def get_db():
    global db
    if db is None:
        db = SnowflakeClient()
    return db


# ==========================
# MCP TOOLS
# ==========================

# Tool: Retrieve employee basic information
@mcp.tool()
def get_employee(employee_id: int) -> dict:
    """
    Fetch employee basic details.

    Args:
        employee_id (int): Employee ID

    Returns:
        dict: Employee info
    """
    return db.fetch_employee(employee_id)

# Tool: Get leave balance for an employee
@mcp.tool()
def get_leave_balance(employee_id: int) -> list:
    """
    Fetch leave balances for an employee.
    """
    db = get_db()
    return db.fetch_leave_balance(employee_id)

# Tool:- Get leave_history for an employee
@mcp.tool()
def get_leave_history(employee_id: int) -> list:
    """
    Fetch complete leave history for an employee.
    """
    return db.fetch_leave_history(employee_id)

@mcp.tool()
def health_check() -> str:
    """Verify MCP server is running"""
    return "leave-manager is running"

# ==========================
# START SERVER
# ==========================

if __name__ == "__main__":
    mcp.run()