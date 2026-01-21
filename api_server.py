from flask import Flask, jsonify, send_from_directory
import mysql.connector
import os
import webbrowser
import threading

# link to dashboard site
app = Flask(__name__)

# dashboard main page
@app.route('/dashboard')
def dashboard_home():
   return send_from_directory(os.path.join(os.getcwd(), 'dashboard'), 'index.html')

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
           "timestamp": row["collected_at"].isoformat()
       })
   return jsonify(formatted)

def open_browser():
   webbrowser.open("http://127.0.0.1:5000/dashboard")

if __name__ == '__main__':
   threading.Timer(1.0, open_browser).start()
   app.run(host='0.0.0.0', port=5000, debug=True)