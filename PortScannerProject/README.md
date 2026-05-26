# Python Port Scanner

## Overview
The Python Port Scanner is a beginner-friendly cybersecurity project developed using Python.  
This tool scans a target IP address and checks which ports are open within a specified range.

The project helps students understand:
- Basic networking
- Socket programming
- Port scanning concepts
- Python automation

---

# Features
- Scan ports within a custom range
- Detect open ports
- User-friendly terminal output
- Fast scanning using socket timeout
- Displays total scan completion time

---

# Technologies Used
- Python 3
- Socket Module
- Datetime Module

---

# Project Structure

```text
PortScannerProject/
│
├── scanner.py
├── README.md
```

---

# Requirements

## Software Requirements
- Python 3.x
- VS Code or any Python IDE

---

# Installation

## Step 1 — Clone Repository

```bash
git clone https://github.com/parimalanagaraj07/portscanner.git
```

---

## Step 2 — Open Project Folder

```bash
cd portscanner
```

---

## Step 3 — Run the Program

```bash
python scanner.py
```

---

# How It Works

1. User enters target IP address
2. User enters starting port
3. User enters ending port
4. Program scans each port
5. Open ports are displayed
6. Scan completion time is shown

---

# Example Output

```text
==================================================
        PYTHON PORT SCANNER
==================================================

Enter IP address: 127.0.0.1
Enter starting port: 20
Enter ending port: 25

Scanning 127.0.0.1 from port 20 to 25...

--------------------------------------------------
No open ports found.
--------------------------------------------------

Scanning completed in: 0:00:03.070724
==================================================
```

---

# Learning Outcomes
This project helped in understanding:
- Python socket programming
- TCP connections
- Basic cybersecurity concepts
- Port scanning techniques
- Terminal-based application development

---

# Future Improvements
- GUI version using Tkinter
- Multi-threaded scanning
- Banner grabbing
- Service detection
- Export scan reports

---

# Disclaimer
This project is developed strictly for educational purposes only.

Use this tool only on:
- Your own systems
- Authorized networks
- Educational lab environments

Unauthorized scanning may violate network policies and cybersecurity laws.

---

# Author
Parimala Nagaraj

---

# License
This project is open-source and free to use for educational purposes.