# 🛡 Basic Antivirus Simulation

A Python-based signature-based antivirus simulation.

## Features
- SHA-256 file hashing
- Signature-based detection
- Folder scanning
- Quarantine system
- GUI version using Tkinter

## How It Works
The program scans files in a selected folder, generates SHA-256 hashes,
and compares them with known malware signatures stored in signatures.txt.

If a match is found, the file is moved to a quarantine folder.

## Run CLI Version
python scanner.py

## Run GUI Version
python scanner_gui.py

## Limitations
- Cannot detect zero-day malware
- No behavioral analysis
- Requires manual signature updates

This project is for educational purposes only.