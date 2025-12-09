from flask import Flask, jsonify
import os
import psycopg2

app = Flask(__name__)

# Configuration de la base via variables d'environnement
db_host = os.environ.get("DB_HOST", "postgresdb")
db_name = os.environ.get("DB_NAME", "mydb")
db_user = os.environ.get("DB_USER", "marc")
db_pass = os.environ.get("DB_PASS", "secretpass")

# Connexion PostgreSQL
conn = psycopg2.connect(
    host=db_host,
    dbname=db_name,
    user=db_user,
    password=db_pass
)

@app.route("/")
def home():
    return jsonify(message="Hello from the API!")

@app.route("/health")
def health():
    return jsonify(status="ok")

@app.route("/add")
def add():
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS test (id SERIAL PRIMARY KEY, msg TEXT);")
    cur.execute("INSERT INTO test (msg) VALUES ('Hello DB');")
    conn.commit()
    return jsonify(status="inserted")

@app.route("/list")
def list():
    cur = conn.cursor()
    cur.execute("SELECT * FROM test;")
    rows = cur.fetchall()
    return jsonify(rows)

if __name__ == "__main__":
    port = int(os.environ.get("API_PORT", 5000))
    # ⚠️ Important : écouter sur 0.0.0.0 pour être accessible depuis l'extérieur du conteneur
    app.run(host="0.0.0.0", port=port)

