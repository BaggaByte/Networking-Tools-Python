## Offline installation

Install with python -m pip install ".[charts]" and run subnet-map 192.0.2.7 24 --png chart.png on a headless machine. The output must be a new path. For a standard-library-only runtime install with python -m pip install . and use --text. The package includes only the offline calculator.

Run `python subnet_analyzer.py 192.0.2.7 24 --text` for an offline example with Python 3.13. Install matplotlib and omit `--text` for the chart. Run `python -m unittest discover -s tests` to check boundary cases.

# Networking & Cybersecurity Tools

A collection of Python scripts designed to automate networking tasks and visualize core IT concepts. This repository is part of my journey as a BCA student specializing in Cybersecurity.

## 🛠 Project 1: Subnet & IP Analyzer

This tool helps visualize how IPv4 addresses are processed by hardware by converting decimal IPs into their binary equivalents and identifying Network/Host portions.

### 🚀 Features
- Converts standard IPv4 (Decimal) to Binary.
- Identifies Network vs. Host bit distribution based on CIDR notation.
- Helps students and IT professionals visualize subnetting logic.

### 📖 Learning Objectives
By building this, I mastered:
- The relationship between IP addresses and the 32-bit binary system.
- How Subnet Masks act as "filters" for network traffic.
- Python string manipulation and bitwise logic concepts.

The Example of Visual of IPv4 Subnet Structure
<img width="1000" height="200" alt="Figure_1" src="https://github.com/user-attachments/assets/8b47f9b8-bd42-44ba-929f-2262e480e99b" />

### 💻 How to Run
1. Ensure you have Python installed.
2. Run the script:
   ```bash
   python subnet_analyzer.py
   ```

## Single-host connectivity check

The standalone quick_ping.py.py script accepts one IP address or DNS hostname and invokes the system ping utility with separate arguments. It times out after ten seconds. Exit 0 means the system command reported success, 1 indicates an unsuccessful reply and 2 indicates invalid input, timeout or an unavailable utility. The tests mock the process and send no traffic.
