from datetime import datetime, timezone
import os
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = os.environ.get("CAMPUS_DB_PATH", "/tmp/smart_campus.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            register_no TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            semester INTEGER NOT NULL,
            sgpa REAL NOT NULL,
            result_status TEXT NOT NULL,
            fee_due_inr INTEGER NOT NULL
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            isbn TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            available_copies INTEGER NOT NULL
        )
        """
    )
    sample_students = [
        ("192511115", "D Raghul", 3, 8.92, "PASS", 0),
        ("192511201", "Sample Student A", 3, 8.45, "PASS", 15000),
        ("192511202", "Sample Student B", 5, 7.80, "PASS", 0),
    ]
    cur.executemany(
        "INSERT OR IGNORE INTO students VALUES (?, ?, ?, ?, ?, ?)",
        sample_students,
    )
    sample_books = [
        ("978-0133591620", "Distributed and Cloud Computing", "Kai Hwang", 4),
        ("978-1118080054", "Cloud Computing Bible", "Barrie Sosinsky", 2),
        ("978-1491950357", "Designing Data-Intensive Applications", "Martin Kleppmann", 3),
    ]
    cur.executemany(
        "INSERT OR IGNORE INTO books VALUES (?, ?, ?, ?)",
        sample_books,
    )
    conn.commit()
    conn.close()


init_db()


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "service": "smart-campus-api",
        "status": "UP",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }), 200


@app.route("/api/v1/results/<register_no>", methods=["GET"])
def get_result(register_no):
    conn = get_db()
    row = conn.execute(
        "SELECT register_no, name, semester, sgpa, result_status FROM students WHERE register_no = ?",
        (register_no,),
    ).fetchone()
    conn.close()
    if row is None:
        return jsonify({
            "error": "STUDENT_NOT_FOUND",
            "message": f"No exam result record found for register_no '{register_no}'",
        }), 404
    return jsonify(dict(row)), 200


@app.route("/api/v1/fees/<register_no>", methods=["GET"])
def get_fee_status(register_no):
    conn = get_db()
    row = conn.execute(
        "SELECT register_no, name, fee_due_inr FROM students WHERE register_no = ?",
        (register_no,),
    ).fetchone()
    conn.close()
    if row is None:
        return jsonify({
            "error": "STUDENT_NOT_FOUND",
            "message": f"No fee record found for register_no '{register_no}'",
        }), 404
    data = dict(row)
    data["status"] = "PAID" if data["fee_due_inr"] == 0 else "PENDING"
    return jsonify(data), 200


@app.route("/api/v1/library/search", methods=["GET"])
def search_books():
    q = request.args.get("q", "").strip()
    conn = get_db()
    rows = conn.execute(
        "SELECT isbn, title, author, available_copies FROM books WHERE LOWER(title) LIKE ? OR LOWER(author) LIKE ?",
        (f"%{q.lower()}%", f"%{q.lower()}%"),
    ).fetchall()
    conn.close()
    return jsonify({"query": q, "count": len(rows), "books": [dict(r) for r in rows]}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)
