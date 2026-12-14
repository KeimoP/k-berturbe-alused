import sqlite3

with sqlite3.connect(":memory:") as db:
    db.execute("CREATE TABLE users(name TEXT)")
    db.executemany("INSERT INTO users VALUES (?)", [("Mari",), ("O'Neil",)])

    for name in ("O'Neil", "Puuduv' nimi"):
        result = db.execute("SELECT name FROM users WHERE name = ?", (name,)).fetchall()
        print(f"{name!r} -> {result}")
