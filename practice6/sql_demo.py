import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()
cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
cursor.executemany("INSERT INTO users (name) VALUES (?)", [("alice",), ("bob",)])

def safe_find(username: str):
    cursor.execute("SELECT name FROM users WHERE name = ?", (username,))
    return cursor.fetchall()

print("Существующий (alice):", safe_find("alice"))
print("Несуществующий (charlie):", safe_find("charlie"))
print("Попытка SQLi (' OR '1'='1):", safe_find("' OR '1'='1"))
conn.close()
