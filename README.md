# Python SOC Log Analysis

**Author:** Kazeem Adeola Abayomi  
**GitHub:** [https://github.com/adeschrodinger](https://github.com/adeschrodinger)  
**LinkedIn:** [https://www.linkedin.com/in/kazeem-abayomi-87188267](https://www.linkedin.com/in/kazeem-abayomi-87188267)

---

## Overview

This project contains **SOC-focused Python scripts** designed for **authentication log monitoring and analysis**.  

It demonstrates hands-on skills in:

- Parsing SSH authentication logs  
- Detecting failed login attempts  
- Sending alerts for suspicious activity  
- Using Python for basic SOC automation  

This was part of a **self-directed 30-day cybersecurity journey** using Kali Linux, Nmap, Wireshark, and Snort.

---

## Project Structure

| File | Description |
|------|-------------|
| `basic_log_counter.py` | Counts all failed login attempts in a log file |
| `failed_login_alert.py` | Alerts when failed login attempts exceed a threshold |
| `ssh_failed_login_parser.py` | Parses SSH authentication logs for failed login attempts |
| `soc_work.py` | Additional SOC practice scripts |
| `auth.log` | Sample authentication log (anonymized for demonstration) |
| `README.md` | Project documentation |

---

## Usage

1. Clone the repository:

```bash
git clone https://github.com/adeschrodinger/python-soc-log-analysis.git
cd python-soc-log-analysis
