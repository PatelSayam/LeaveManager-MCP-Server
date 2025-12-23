"""
Snowflake client for Leave Manager MCP Server
"""

import snowflake.connector
from config import SNOWFLAKE_CONFIG
from logger_config import logger
    
class SnowflakeClient:
    """Handles Snowflake DB operations."""

    def __init__(self):
        logger.info("Initializing Snowflake client")
        self.conn = snowflake.connector.connect(**SNOWFLAKE_CONFIG)
        logger.info("Snowflake connection established")


    def fetch_employee(self, employee_id: int) -> dict:
        query = """
        SELECT employee_id, employee_name, department, manager_id
        FROM employee
        WHERE employee_id = %s
        """
        cur = self.conn.cursor()
        cur.execute(query, (employee_id,))
        row = cur.fetchone()
        cur.close()

        if not row:
            return {"error": "Employee not found"}

        return {
            "employee_id": row[0],
            "employee_name": row[1],
            "department": row[2],
            "manager_id": row[3],
        }

    def fetch_leave_balance(self, employee_id: int) -> list:
        query = """
        SELECT leave_type, balance_days
        FROM employee_leave_balance
        WHERE employee_id = %s
        """
        cur = self.conn.cursor()
        cur.execute(query, (employee_id,))
        rows = cur.fetchall()
        cur.close()

        return [
            {"leave_type": r[0], "balance_days": float(r[1])}
            for r in rows
        ]

    def fetch_leave_history(self, employee_id: int) -> list:
        query = """
        SELECT leave_type, start_date, end_date, total_days, request_status
        FROM employee_leave
        WHERE employee_id = %s
        ORDER BY start_date DESC
        """
        cur = self.conn.cursor()
        cur.execute(query, (employee_id,))
        rows = cur.fetchall()
        cur.close()

        return [
            {
                "leave_type": r[0],
                "start_date": str(r[1]),
                "end_date": str(r[2]),
                "total_days": float(r[3]),
                "status": r[4],
            }
            for r in rows
        ]
