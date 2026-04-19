from database.db import connect

def create_tables():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS events(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

    )

    """)

    conn.commit()
    conn.close()
