import sqlite3

conn = sqlite3.connect("split.db")
conn.execute("PRAGMA foreign_keys = ON")

with conn:
    group = conn.execute("INSERT INTO groups (name) VALUES (?)", ("Viagem",))
    gro_id = group.lastrowid

    current = conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", ("Ana", "ana@gmail.com"))
    current_id = current.lastrowid
    conn.execute("INSERT INTO group_members (group_id, user_id) VALUES (?, ?)", (gro_id, current_id))

    current = conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", ("Bia", "bia@gmail.com"))
    current_id = current.lastrowid
    conn.execute("INSERT INTO group_members (group_id, user_id) VALUES (?, ?)", (gro_id, current_id))

    current = conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", ("Caio", "caio@gmail.com"))
    current_id = current.lastrowid
    conn.execute("INSERT INTO group_members (group_id, user_id) VALUES (?, ?)", (gro_id, current_id))

for linha in conn.execute("SELECT * FROM *"):
    print(linha)
conn.close()
