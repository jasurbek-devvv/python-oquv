import sqlite3

conn = sqlite3.connect("talabalar.db")
cur = conn.cursor()

ism = input("Ism: ")
yosh = int(input("Yosh: "))

cur.execute("INSERT INTO talabalar (ism, yosh) VALUES (?, ?)", (ism, yosh))
conn.commit()

cur.execute("SELECT * FROM talabalar")
for qator in cur.fetchall():
    print(qator)

conn.close()    