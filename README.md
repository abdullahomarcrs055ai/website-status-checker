# Website Status Checker 🌐

A simple Python networking utility that checks whether a website or server is online and reachable using Python's built-in `socket` module.

## How It Works
- Prompts the user to enter a domain name (e.g., `google.com`).
- Attempts to establish a TCP connection to port `80` (HTTP) with a 3-second timeout.
- Uses `try/except` error handling to cleanly report whether the host is `ONLINE` or `OFFLINE`.

## How to Run
1. Make sure Python is installed on your machine.
2. Run the script in your terminal:
   ```bash
   python website_checker.py
   ```
3. Enter any domain name to check its connectivity status.
