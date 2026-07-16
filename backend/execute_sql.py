import sqlite3

def run_sql(query):
    try:
        # Connect to the database
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        # Execute the SQL query
        cursor.execute(query)

        # Fetch results
        rows = cursor.fetchall()

        columns = [description[0] for description in cursor.description]

        # Close connection
        conn.close()

        return {
            "success": True,
            "message": "SQL query executed successfully.",
            "columns": columns,
            "data": rows
        }

    except Exception as e:
        return {
            "success": False,
            "message": "Failed to execute SQL query.",
            "error": str(e)
        }