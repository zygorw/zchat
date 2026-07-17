import sqlite3

conn = sqlite3.connect('zchat.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM users")
veriler = cursor.fetchall()

print("--- KAYITLI KULLANICILAR ---")
for satir in veriler:
    print(satir)

conn.close()