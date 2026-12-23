import sqlite3

conn = sqlite3.connect("talabalar.db")
cur = conn.cursor()

cur.execute("SELECT * FROM talabalar WHERE yosh > 20")
print(cur.fetchall())

cur.execute("UPDATE talabalar SET yosh = 22 WHERE ism = 'Ali'")
conn.commit()

cur.execute("SELECT ism, yosh FROM talabalar")
for qator in cur.fetchall():
    print(qator)

conn.close()    
