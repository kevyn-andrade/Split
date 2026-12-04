import sqlite3

conn = sqlite3.connect("split.db")
conn.execute("PRAGMA foreign_keys = ON")

with conn:
    conn.execute("""
                    CREATE TABLE IF NOT EXISTS users(
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL
                    )
    """)
    conn.execute("""
                    CREATE TABLE IF NOT EXISTS groups(
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                    )
    """)
    conn.execute("""
                    CREATE TABLE IF NOT EXISTS group_members(
                    group_id INTEGER NOT NULL REFERENCES groups(id),
                    user_id INTEGER NOT NULL REFERENCES users(id),
                    PRIMARY KEY (group_id, user_id)
                    )
    """)
    conn.execute("""
                    CREATE TABLE IF NOT EXISTS expenses(
                    id INTEGER PRIMARY KEY,
                    group_id INTEGER NOT NULL REFERENCES groups(id),
                    payer_id INTEGER NOT NULL REFERENCES users(id),
                    description TEXT NOT NULL,
                    amount_cents INTEGER NOT NULL CHECK (amount_cents > 0),
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                    )
    """)
    conn.execute("""
                    CREATE TABLE IF NOT EXISTS expense_splits(
                    expense_id INTEGER NOT NULL REFERENCES expenses(id),
                    user_id INTEGER NOT NULL REFERENCES users(id),
                    share_cents INTEGER NOT NULL CHECK (share_cents >= 0),
                    PRIMARY KEY (expense_id, user_id)
                    )
    """)
    conn.execute("""
                    CREATE TABLE IF NOT EXISTS settlements(
                    id INTEGER PRIMARY KEY,
                    group_id INTEGER NOT NULL REFERENCES groups(id),
                    from_user_id INTEGER NOT NULL REFERENCES users(id),
                    to_user_id INTEGER NOT NULL REFERENCES users(id),
                    amount_cents INTEGER NOT NULL CHECK (amount_cents > 0),
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    CHECK (from_user_id <> to_user_id)
                    )
    """)

for linha in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'"):
    print(linha)
conn.close()
