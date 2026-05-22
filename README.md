# Python File Integrity Monitor (FIM)

A lightweight, platform-independent Python utility designed to monitor a target directory for unauthorized file modifications, additions, or deletions using SHA-256 cryptographic hashing.

## Features
* **Baseline Generation:** Scans a target directory and computes unique SHA-256 hashes for all existing files, saving them to `baseline.txt`.
* **Real-Time Monitoring:** Continuously audits the directory every 2 seconds and generates instant console alerts if a file is tampered with, created, or deleted.
* **Zero Dependencies:** Built entirely using Python's standard library (`os`, `hashlib`, `time`) so it runs on any machine without extra setups.

## How to Run
1. Run the script using Python: `python fim.py`
2. Enter `1` to generate a secure baseline snapshot of your folder.
3. Enter `2` to start the live monitoring loop.
