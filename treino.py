import sqlite3

conn = sqlite3.connect("treino.db")
conn.execute("PRAGMA foreign_keys = ON")

with conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS leitores (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            idade INTEGER NOT NULL CHECK (idade > 0)
        )
    """)

testes = [
    ("Ana", "ana@x.com", 30),
    ("Outra Ana", "ana@x.com", 25),
    (None, "bia@x.com", 20),
    ("Caio", "caio@x.com", -5),
]

for dados in testes:
    try:
        with conn:
            conn.execute("INSERT INTO leitores (nome, email, idade) VALUES (?, ?, ?)", dados)
        print("ACEITO: ", dados)
    except sqlite3.IntegrityError as erro:
        print("RECUSADO: ", dados, "->", erro)

print(conn.execute("SELECT * FROM leitores").fetchall())

conn.close()
