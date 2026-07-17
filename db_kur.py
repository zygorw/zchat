import sqlite3

# Veritabanına bağlan (dosya yoksa otomatik oluşturur)
conn = sqlite3.connect('zchat.db')
cursor = conn.cursor()

# Kullanıcılar tablosunu oluştur
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        email TEXT NOT NULL,
        password TEXT NOT NULL,
        verification_code TEXT,
        is_verified BOOLEAN DEFAULT 0
    )
''')

conn.commit()
conn.close()
print("Veritabanı ve 'users' tablosu başarıyla oluşturuldu!")