import os
import hashlib
import shutil

SIGNATURE_FILE = "signatures.txt"
QUARANTINE_FOLDER = "quarantine"


def load_signatures():
    if not os.path.exists(SIGNATURE_FILE):
        return set()
    with open(SIGNATURE_FILE, "r") as f:
        return {line.strip() for line in f if line.strip()}


def generate_hash(file_path):
    try:
        with open(file_path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except:
        return None


def scan_directory(folder):
    signatures = load_signatures()

    if not os.path.exists(QUARANTINE_FOLDER):
        os.makedirs(QUARANTINE_FOLDER)

    total_files = 0
    infected_files = 0

    print("\nScanning Started...\n")

    for root, dirs, files in os.walk(folder):
        for file in files:
            total_files += 1
            path = os.path.join(root, file)
            file_hash = generate_hash(path)

            if file_hash and file_hash in signatures:
                infected_files += 1
                print(f"[INFECTED] {file}")
                shutil.move(path, os.path.join(QUARANTINE_FOLDER, file))
            else:
                print(f"[SAFE] {file}")

    print("\nScan Completed.")
    print(f"Total Files: {total_files}")
    print(f"Infected Files: {infected_files}")


if __name__ == "__main__":
    folder = input("Enter folder path to scan: ")

    if os.path.exists(folder):
        scan_directory(folder)
    else:
        print("Invalid folder path!")