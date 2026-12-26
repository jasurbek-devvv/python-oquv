import sqlite3

conn = sqlite3.connect("universitet.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS talabalar")
cur.execute("DROP TABLE IF EXISTS fakultetlar")

cur.execute("CREATE TABLE fakultetlar (id INTEGER PRIMARY KEY, nom TEXT)")
cur.execute("CREATE TABLE TALABALAR (id INTEGER PRIMARY KEY, ism TEXT, fakultet_id INTEGER)")

cur.execute("INSERT INTO fakultetlar (nom) VALUES ('Telekomunikatsiya')")
cur.execute("INSERT INTO fakultetlar (nom) VALUES ('Energetika')")
cur.execute("INSERT INTO fakultetlar (nom) VALUES ('Telekomunikatsiya va Kiberxavfsizlik')")

cur.execute("INSERT INTO talabalar (ism, fakultet_id) VALUES ('Ali', 1)")
cur.execute("INSERT INTO talabalar (ism, fakultet_id) VALUES ('Vali', 2)")
cur.execute("INSERT INTO talabalar (ism, fakultet_id) VALUES ('Sardor', 1)")
cur.execute("INSERT INTO talabalar (ism, fakultet_id) VALUES ('Jasurbek', 3)")
conn.commit()

cur.execute("""
SELECT talabalar.ism, fakultetlar.nom
FROM talabalar 
JOIN fakultetlar 
ON talabalar.fakultet_id = fakultetlar.id
WHERE fakultetlar.nom = 'Telekomunikatsiya'
""")
for qator in cur.fetchall():
    print(qator)

conn.close()    