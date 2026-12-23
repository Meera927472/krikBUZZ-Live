import os, sqlite3
db = sqlite3.connect(os.getenv("DB_PATH", "krik.db"), check_same_thread=False, isolation_level=None)
db.row_factory = sqlite3.Row
db.executescript("PRAGMA journal_mode=WAL;" + """
CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,email TEXT UNIQUE,name TEXT,pw TEXT,role TEXT);
CREATE TABLE IF NOT EXISTS balls(match TEXT,seq INTEGER,innings INTEGER,over INTEGER,data TEXT,PRIMARY KEY(match,seq));
CREATE TABLE IF NOT EXISTS preds(match TEXT,user INTEGER,innings INTEGER,over INTEGER,bucket TEXT,points INTEGER,UNIQUE(match,user,innings,over));
CREATE TABLE IF NOT EXISTS chat(id INTEGER PRIMARY KEY,match TEXT,name TEXT,text TEXT);
""")
