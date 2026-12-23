import sqlite3

conn = sqlite3.connect("talabalar.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS talabalar (id INTEGER PRIMARY KEY, ism TEXT, yosh INTEGER)")
cur.execute("INSERT INTO talabalar (ism, yosh) VALUES ('Ali', 20)")
cur.execute("INSERT INTO talabalar (ism, yosh) VALUES ('Vali', 21)")
conn.commit()

cur.execute("SELECT * FROM talabalar")
for qator in cur.fetchall():
    print(qator)

conn.close()    