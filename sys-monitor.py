import psutil
import time
import requests
import os
from datetime import datetime


LOG_FILE = "system_log.txt"
SLACK_WEBHOOK = os.getenv("SLACK_WEBHOOK_URL")
# CPU Usage
# cpu_usage = psutil.cpu_percent(interval=1)
# print(f"CPU Usage: {cpu_usage}%")

# Memory Usage
# memory = psutil.virtual_memory()
# print(f"Memory Usage: {memory.percent}% used of {memory.total / (1024 ** 3):.2f} GB")

# Disk Usage
# disk = psutil.disk_usage('/')
# print(f"Disk Usage: {disk.percent}% used of {disk.total / (1024 ** 3):.2f} GB")

# Network Statistics
# net_io = psutil.net_io_counters()
# print(f"Network - Sent: {net_io.bytes_sent / (1024 ** 2):.2f} MB, Received: {net_io.bytes_recv / (1024 ** 2):.2f} MB")

# Battery Status (if applicable)
# if psutil.sensors_battery():
#     battery = psutil.sensors_battery()
#     print(f"Battery: {battery.percent}% {'Charging' if battery.power_plugged else 'Not Charging'}")

while True:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    #print(f"[{timestamp}] CPU: {cpu}%, Memory: {memory}%, Disk: {disk}%")
    log_entry = f"[{timestamp}] CPU: {cpu}%, Memory: {memory}%, Disk: {disk}%\n"


    if cpu > 1:
        print("⚠️ High CPU usage detected!")
        message = {"text" : "⚠️ High CPU usage detected!"}
        requests.post(SLACK_WEBHOOK, json=message)
    if memory > 80:
        print("⚠️ High Memory usage detected!")
    if disk > 90:
        print("⚠️ High Disk usage detected!")

    with open(LOG_FILE, "a") as log_file:
        log_file.write(log_entry)

        print(log_entry.strip())


    time.sleep(5)
