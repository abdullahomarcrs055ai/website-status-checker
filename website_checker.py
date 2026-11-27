import socket

def check_website(host):
    try:
        # Create a network socket and try to connect to port 80
        socket.create_connection((host, 80), timeout=3)
        print(f"{host} is ONLINE ✅")
    except OSError:
        print(f"{host} is OFFLINE ❌")

# Main program
print("--- Website Status Checker ---")
website = input("Enter website domain (e.g., google.com): ")
check_website(website)
