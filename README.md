# Python SOC Log Analysis Scripts

This project contains beginner-friendly Python scripts used to analyze authentication logs, similar to tasks performed by Security Operations Center (SOC) analysts.

## Tools & Skills Used
- Python (file handling, loops, conditionals)
- Linux command line
- Log analysis (auth.log)
- SSH brute-force detection concepts

## Scripts Included

### 1. basic_log_counter.py
Counts failed login attempts in an authentication log file.

### 2. failed_login_alert.py
Raises an alert when failed login attempts exceed a defined threshold.

### 3. ssh_failed_login_parser.py
Parses real-world SSH authentication logs and extracts failed login attempts.

### 4. soc_work.py
A combined SOC-style script for monitoring authentication activity.

## Sample Log
`auth.log` contains simulated SSH authentication log entries for testing.

## Learning Outcome
- Understand real-world Linux authentication logs
- Detect suspicious login activity
- Build Python scripts for SOC monitoring tasks

