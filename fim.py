import os
import hashlib
import time

# The directory you want to monitor (you can change this path)
WATCH_DIRECTORY = "./monitor_me"
BASELINE_FILE = "baseline.txt"


def calculate_sha256(filepath):
    """Calculate the SHA-256 hash of a file to check its integrity."""
    hasher = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            while chunk := f.read(4096):
                hasher.update(chunk)
        return hasher.hexdigest()
    except FileNotFoundError:
        return None


def create_baseline():
    """Scan the folder and save the current state of files."""
    print(f"[+] Creating baseline for directory: {WATCH_DIRECTORY}")
    if not os.path.exists(WATCH_DIRECTORY):
        os.makedirs(WATCH_DIRECTORY)
        print(
            f"[!] Created empty directory '{WATCH_DIRECTORY}'. Add some files and re-run.")
        return

    with open(BASELINE_FILE, "w") as f:
        for root, _, files in os.walk(WATCH_DIRECTORY):
            for file in files:
                filepath = os.path.join(root, file)
                file_hash = calculate_sha256(filepath)
                f.write(f"{filepath}|{file_hash}\n")
    print("[+] Baseline successfully saved to baseline.txt")


def monitor_changes():
    """Compare current files against the saved baseline."""
    if not os.path.exists(BASELINE_FILE):
        print(
            "[-] Baseline file not found. Please run the script to create a baseline first.")
        return

    # Load baseline into memory
    baseline = {}
    with open(BASELINE_FILE, "r") as f:
        for line in f:
            if "|" in line:
                filepath, file_hash = line.strip().split("|")
                baseline[filepath] = file_hash

    print("[+] Monitoring started... Press Ctrl+C to stop.")

    try:
        while True:
            current_files = []
            # Scan current files
            for root, _, files in os.walk(WATCH_DIRECTORY):
                for file in files:
                    filepath = os.path.join(root, file)
                    current_files.append(filepath)
                    current_hash = calculate_sha256(filepath)

                    # Check for new files
                    if filepath not in baseline:
                        print(f"[ALERT] NEW FILE DETECTED: {filepath}")
                        baseline[filepath] = current_hash
                    # Check for modified files
                    elif current_hash != baseline[filepath]:
                        print(f"[ALERT] FILE MODIFIED: {filepath}")
                        baseline[filepath] = current_hash

            # Check for deleted files
            for filepath in list(baseline.keys()):
                if filepath not in current_files:
                    print(f"[ALERT] FILE DELETED: {filepath}")
                    del baseline[filepath]

            time.sleep(2)
    except KeyboardInterrupt:
        print("\n[+] Monitoring stopped.")


if __name__ == "__main__":
    choice = input(
        "Enter '1' to create baseline, '2' to start real-time monitoring: ")
    if choice == '1':
        create_baseline()
    elif choice == '2':
        monitor_changes()
    else:
        print("Invalid choice.")
