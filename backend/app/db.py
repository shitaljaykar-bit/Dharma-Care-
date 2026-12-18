import sqlite3, time
from contextlib import contextmanager
from pathlib import Path

SCHEMA = (Path(__file__).parent / "schema.sql").read_text()
SEED = [("Panchavati Seva Dharamshala", "Panchavati", 24),
        ("Trimbak Yatri Niwas", "Trimbakeshwar", 16),
        ("Godavari Ghat Bhakta Niwas", "Ramkund", 30)]  # synthetic

now = lambda: int(time.time())

@contextmanager
def tx(path):
    """One transaction per request: all changes commit together or not at all."""
    conn = sqlite3.connect(path, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        conn.execute("BEGIN IMMEDIATE")  # takes the write lock, so two requests cannot race
        yield conn
        conn.execute("COMMIT")
    except BaseException:
        conn.execute("ROLLBACK")
        raise
    finally:
        conn.close()

def init_db(path):
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA)
    if not conn.execute("SELECT 1 FROM facilities").fetchone():
        for name, area, n in SEED:
            fid = conn.execute("INSERT INTO facilities(name,area,updated_at) VALUES(?,?,?)",
                               (name, area, now())).lastrowid
            conn.executemany("INSERT INTO beds(facility_id,code) VALUES(?,?)",
                             [(fid, f"B{i + 1}") for i in range(n)])
    conn.commit()
    conn.close()
