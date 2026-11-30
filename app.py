import os
import time
import pymysql
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def connection():
    return pymysql.connect(host=os.getenv('DB_HOST', 'db'), user=os.getenv('DB_USER', 'taskuser'), password=os.getenv('DB_PASSWORD', ''), database=os.getenv('DB_NAME', 'tasksdb'), cursorclass=pymysql.cursors.DictCursor, connect_timeout=5)

def initialize():
    for attempt in range(30):
        try:
            with connection() as db:
                with db.cursor() as cursor:
                    cursor.execute('CREATE TABLE IF NOT EXISTS tasks (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255) NOT NULL, completed BOOLEAN NOT NULL DEFAULT FALSE)')
                db.commit()
            return
        except pymysql.OperationalError:
            if attempt == 29:
                raise
            time.sleep(2)

@app.get('/health')
def health():
    with connection() as db:
        db.ping(reconnect=False)
    return {'status': 'ok'}

@app.get('/')
def home():
    with connection() as db:
        with db.cursor() as cursor:
            cursor.execute('SELECT * FROM tasks ORDER BY id DESC')
            tasks = cursor.fetchall()
    return render_template('index.html', tasks=tasks)

@app.post('/add')
def add():
    name = request.form.get('task', '').strip()
    if name:
        with connection() as db:
            with db.cursor() as cursor:
                cursor.execute('INSERT INTO tasks (name) VALUES (%s)', (name[:255],))
            db.commit()
    return redirect(url_for('home'))

@app.post('/complete/<int:task_id>')
def complete(task_id):
    with connection() as db:
        with db.cursor() as cursor:
            cursor.execute('UPDATE tasks SET completed = TRUE WHERE id = %s', (task_id,))
        db.commit()
    return redirect(url_for('home'))

@app.post('/delete/<int:task_id>')
def delete(task_id):
    with connection() as db:
        with db.cursor() as cursor:
            cursor.execute('DELETE FROM tasks WHERE id = %s', (task_id,))
        db.commit()
    return redirect(url_for('home'))

if __name__ == '__main__':
    initialize()
    app.run(host='0.0.0.0', port=5000)
