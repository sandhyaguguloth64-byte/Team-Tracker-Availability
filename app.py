from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('team.db')
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS team (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        role TEXT,
        available INTEGER
    )
    ''')

    cur.execute("SELECT COUNT(*) FROM team")
    if cur.fetchone()[0] == 0:
        members = [
            ("Alex Rivers", "Senior Developer", 1),
            ("Samantha Chen", "UX Designer", 0),
            ("Jordan Taylor", "Project Manager", 1),
            ("Maria Garcia", "Marketing Lead", 0)
        ]

        cur.executemany(
            "INSERT INTO team(name, role, available) VALUES(?,?,?)",
            members
        )

    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect('team.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM team")
    members = cur.fetchall()

    conn.close()

    return render_template('index.html', members=members)

@app.route('/toggle/<int:id>')
def toggle(id):
    conn = sqlite3.connect('team.db')
    cur = conn.cursor()

    cur.execute(
        "UPDATE team SET available = NOT available WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)