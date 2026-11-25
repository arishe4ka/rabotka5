import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "app.db"
INITIAL_GEAR = [
    ("Палатка двухместная", "Палатка", 2400),
    ("Палатка сверхлёгкая", "Палатка", 980),
    ("Спальник летний", "Спальный мешок", 850),
    ("Спальник зимний", "Спальный мешок", 1650),
    ("Рюкзак походный", "Рюкзак", 1250),
    ("Рюкзак лёгкий", "Рюкзак", 920),
    ("Коврик складной", "Коврик", 610),
    ("Коврик надувной", "Коврик", 780),
    ("Палатка семейная", "Палатка", 3900),
    ("Тент походный", "Тент", 1100),
]

with sqlite3.connect(DB_PATH) as con:
    con.execute("CREATE TABLE IF NOT EXISTS gear (id INTEGER PRIMARY KEY, name TEXT NOT NULL, category TEXT NOT NULL, value INTEGER NOT NULL)")
    if con.execute("SELECT COUNT(*) FROM gear").fetchone()[0] == 0:
        con.executemany("INSERT INTO gear (name, category, value) VALUES (?, ?, ?)", INITIAL_GEAR)

with sqlite3.connect(DB_PATH) as con:
    print("Все записи:")
    for row in con.execute("SELECT * FROM gear ORDER BY id"):
        print(row)
    print("Палатки:")
    for row in con.execute("SELECT * FROM gear WHERE category = ?", ("Палатка",)):
        print(row)
    print("Снаряжение тяжелее 1000 г:")
    for row in con.execute("SELECT * FROM gear WHERE value > ?", (1000,)):
        print(row)
    print("Сортировка по массе:")
    for row in con.execute("SELECT * FROM gear ORDER BY value ASC, id ASC"):
        print(row)
