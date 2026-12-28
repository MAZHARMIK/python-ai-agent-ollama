import sqlite3

DB_FILE = "long_term_memory.db"


# One helper for every SQL command: connect, run, save, close
def run_sql(sql, args=()):
    conn  = sqlite3.connect(DB_FILE)
    rows  = conn.execute(sql, args).fetchall()
    conn.commit()
    conn.close()
    return rows


def init_db():
    run_sql("CREATE TABLE IF NOT EXISTS facts (id INTEGER PRIMARY KEY, fact TEXT UNIQUE)")


def add_fact(fact):
    run_sql("INSERT OR IGNORE INTO facts (fact) VALUES (?)", (fact,))


def list_facts():
    return run_sql("SELECT id, fact FROM facts")
