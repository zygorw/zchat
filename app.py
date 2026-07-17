import os
import psycopg2
import random
from flask import Flask, render_template, request, jsonify
from flask_mail import Mail, Message
from flask_socketio import SocketIO, send

app = Flask(__name__)
app.config['SECRET_KEY'] = 'gizli-anahtar'
socketio = SocketIO(app)

# Mail ayarları
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'zchatadmins@gmail.com'
app.config['MAIL_PASSWORD'] = 'sktn ahpk ljkl mbxw'
mail = Mail(app)

# PostgreSQL bağlantısı
DATABASE_URL = os.environ.get('DATABASE_URL')

def get_db_connection():
    return psycopg2.connect(DATABASE_URL, sslmode='require')

def init_db():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY, 
            username TEXT, 
            email TEXT, 
            password TEXT, 
            verify_code TEXT
        )
    ''')
    conn.commit()
    cur.close()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    code = str(random.randint(100000, 999999))
    
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO users (username, email, password, verify_code) VALUES (%s, %s, %s, %s)', 
                (username, email, password, code))
    conn.commit()
    cur.close()
    conn.close()
    
    try:
        msg = Message("ZChat Doğrulama", sender="zchatadmins@gmail.com", recipients=[email])
        msg.body = f"Merhaba {username}, kodun: {code}"
        mail.send(msg)
    except: pass
    return jsonify({"status": "success"})

@app.route('/verify', methods=['POST'])
def verify():
    email = request.form['email']
    code = request.form['code']
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM users WHERE email = %s AND verify_code = %s', (email, code))
    user = cur.fetchone()
    cur.close()
    conn.close()
    return jsonify({"status": "success" if user else "error"})

@app.route('/chat')
def chat():
    return render_template('chat.html')

@socketio.on('message')
def handle_message(msg):
    send(msg, broadcast=True)

if __name__ == '__main__':
    socketio.run(app) # Render'da debug=True kullanma