import sqlite3

with open("input.txt", "r") as f:
    text = f.read().splitlines()

with sqlite3.connect("puzzle.db") as conn:
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS things (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            value INTEGER NOT NULL
        );
    """)

    for s in text:
        cursor.execute(f"""
            INSERT INTO things (value) VALUES ({int(s)});
        """)

    cursor.execute("""
        SELECT value, count(value)
        FROM things
        GROUP BY value
        ORDER BY count(value) DESC
        LIMIT 3;
    """)

    sol = 1
    for hi in cursor:
        sol *= hi[0]
    print(sol)

    cursor.execute("""
        SELECT value, count(value)
        FROM things
        GROUP BY value
        ORDER BY count(value)
        LIMIT 3;
    """)

    sol = 1
    for hi in cursor:
        sol *= hi[0]
    print(sol)