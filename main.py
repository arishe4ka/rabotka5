import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "app.db"

# Масса указана в граммах. Данные вымышленные.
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


def print_rows(title, rows):
    print(f"\n{title}")
    for row in rows:
        print(row)


def main():
    with sqlite3.connect(DB_PATH) as con:
        con.execute(
            """
            CREATE TABLE IF NOT EXISTS gear (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                value INTEGER NOT NULL
            )
            """
        )

        count = con.execute("SELECT COUNT(*) FROM gear").fetchone()[0]
        if count == 0:
            con.executemany(
                "INSERT INTO gear (name, category, value) VALUES (?, ?, ?)",
                INITIAL_GEAR,
            )

        print_rows("Все туристическое снаряжение:", con.execute(
            "SELECT * FROM gear ORDER BY id"
        ).fetchall())

        print_rows("Снаряжение категории «Палатка»:", con.execute(
            "SELECT * FROM gear WHERE category = ? ORDER BY id", ("Палатка",)
        ).fetchall())

        print_rows("Снаряжение тяжелее 1000 г:", con.execute(
            "SELECT * FROM gear WHERE value > ? ORDER BY id", (1000,)
        ).fetchall())

        print_rows("Снаряжение по возрастанию массы:", con.execute(
            "SELECT * FROM gear ORDER BY value ASC, id ASC"
        ).fetchall())

        # Обновляем массу записи с id=1: добавляем массу новых колышков.
        con.execute("UPDATE gear SET value = ? WHERE id = ?", (2550, 1))
        print_rows("После изменения массы записи id=1:", con.execute(
            "SELECT * FROM gear WHERE id = ?", (1,)
        ).fetchall())

        # Удаляем другую запись (id=2), чтобы показать работу DELETE.
        con.execute("DELETE FROM gear WHERE id = ?", (2,))
        print_rows("Оставшиеся записи после удаления id=2:", con.execute(
            "SELECT * FROM gear ORDER BY id"
        ).fetchall())

    print(f"\nБаза данных сохранена в: {DB_PATH}")


if __name__ == "__main__":
    main()
