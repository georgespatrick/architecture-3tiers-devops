import os
import psycopg2
from flask import Flask

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "db"),
        database=os.environ.get("POSTGRES_DB"),
        user=os.environ.get("POSTGRES_USER"),
        password=os.environ.get("POSTGRES_PASSWORD")
    )

@app.route("/")
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS visites (id SERIAL PRIMARY KEY, horodatage TIMESTAMP DEFAULT CURRENT_TIMESTAMP);")
    cur.execute("INSERT INTO visites DEFAULT VALUES;")
    cur.execute("SELECT COUNT(*) FROM visites;")
    total = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return f"<h1>Architecture 3-Tiers DevOps - Georges Patrick ATAKLA</h1><p>Nombre total de visites enregistrees dans PostgreSQL : <strong>{total}</strong></p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
