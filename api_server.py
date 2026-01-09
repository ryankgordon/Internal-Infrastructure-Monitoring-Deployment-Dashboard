from flask import Flask, jsonify
from flask import Flask, jsonify, send_from_directory
import mysql.connector
import os

import mysql.connector

app = Flask(__name__)

@app.route('/dashboard/<path:filename>')
def dashboard(filename):
    return send_from_directory(os.path.join(os.getcwd(), 'dashboard'), filename)

def get_metrics():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='infrawatch',
            password='password',
            database='infrawatch'
        )
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM system_metrics ORDER BY id DESC LIMIT 10")
        rows = cursor.fetchall()
        return rows
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
        return []
    finally:
        try:
            cursor.close()
            connection.close()
        except:
            pass

@app.route('/')
def health():
    return {"status": "InfraWatch API running", "uptime": "OK"}

@app.route('/metrics', methods=['GET'])
def metrics():
    raw = get_metrics()
    formatted = []
    for row in raw:
        formatted.append({
            "hostname": row["hostname"],
            "cpu_load": float(row["cpu_load"]),
            "memory_used": int(row["memory_used"]),
            "memory_total": int(row["memory_total"]),
            "disk_used": row["disk_used"],
            "disk_total": row["disk_total"],
            "disk_percent": row["disk_percent"],
            "uptime": row["uptime"],
        })
    return jsonify(formatted)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)