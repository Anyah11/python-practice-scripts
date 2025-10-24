# 🐍 Python Practice Scripts

This repository contains my collection of **Python practice scripts**, where I experiment with different programming concepts, automation tasks, and system monitoring tools.  
Each script focuses on a specific skill or idea, helping me improve my proficiency in Python and DevOps-related scripting.

---

## 📜 Current Script: `system_monitor.py`

### 🔍 Description
This script continuously monitors your system's **CPU**, **memory**, and **disk usage**.  
It logs system performance data to a file (`system_log.txt`) and can also send **alerts to Slack** when CPU usage exceeds a defined threshold.

### ⚙️ Features
- Logs system metrics (CPU, memory, and disk) with timestamps  
- Detects high usage levels and prints warnings  
- Sends real-time alerts to a **Slack channel** using a webhook  
- Runs continuously with periodic updates every 5 seconds  

---

## 🧠 Requirements
Install the required dependencies before running the script:
```bash
pip install psutil requests
