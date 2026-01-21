#!/usr/bin/env python3
import flask
import os
import subprocess
import mysql.connector
import time 

def get_cpu_load():
    with open("/proc/loadavg", "r") as file:
        load = file.read().split()[0]
    return load

def get_memory_usage():
    result = subprocess.run(
        ["free", "-m"],
        capture_output=True,
        text=True
    )
    lines = result.stdout.splitlines()
    mem_values = lines[1].split()

    total = mem_values[1]
    used = mem_values[2]

    return total, used

def main():
    hostname = os.uname().nodename
    cpu_load = float(get_cpu_load())
    mem_total, mem_used = get_memory_usage()
    disk_total, disk_used, disk_percent = get_disk_usage()
    uptime = get_uptime()

    save_to_database((
        hostname,
        cpu_load,
        int(mem_used),
        int(mem_total),
        disk_used,
        disk_total,
        disk_percent,
        uptime
    ))

    print("Metrics saved to database")

def save_to_database(data):
    connection = mysql.connector.connect(
        host="localhost",
        user="infrawatch",
        password="password",
        database="infrawatch"
    )

    cursor = connection.cursor()

    query = """
    INSERT INTO system_metrics
    (hostname, cpu_load, memory_used, memory_total,
     disk_used, disk_total, disk_percent, uptime)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    cursor.execute(query, data)
    connection.commit()

    cursor.close()
    connection.close()

def get_disk_usage():
    result = subprocess.run(
        ["df", "-h", "/"],
        capture_output=True,
        text=True
    )
    lines = result.stdout.splitlines()
    disk_values = lines[1].split()

    total = disk_values[1]
    used = disk_values[2]
    percent = disk_values[4]

    return total, used, percent

def get_uptime():
    with open("/proc/uptime", "r") as file:
        seconds = float(file.read().split()[0])

    minutes = int(seconds // 60)
    hours = int(minutes // 60)
    days = int(hours // 24)
    return f"{days}d {hours % 24}h {minutes % 60}m"

if __name__ == "__main__":
    while True:
        main()
        time.sleep(10)
