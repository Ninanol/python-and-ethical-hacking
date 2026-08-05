import time
from datetime import datetime, timedelta

# Mock database using a dictionary (Username -> Password)
USER_DATABASE = {
    "admin": "SecurePass123",
    "george": "Python2026",
    "gedion": "CyberDev#1"
}

def login_system():
    failed_attempts = 0
    lockout_until = None
    max_attempts = 5
    lockout_duration_seconds = 60

    print("=== System Authentication ===")

    while True:
        # Check if user is currently locked out
        if lockout_until:
            now = datetime.now()
            if now < lockout_until:
                remaining_seconds = int((lockout_until - now).total_seconds())
                print(f"\n[!] ACCOUNT LOCKED. Temporary security cooldown.")
                print(f"[!] Lockout Timestamp : {lockout_until.strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"[!] Time Remaining     : {remaining_seconds} seconds")
                time.sleep(1)
                continue
            else:
                # Cooldown period expired; reset attempt tracker
                print("\n[*] Lockout period has expired. You may attempt to log in again.")
                lockout_until = None
                failed_attempts = 0

        # Prompt for user input
        username = input("\nEnter Username: ").strip()
        password = input("Enter Password: ").strip()

        # Validate credentials
        if username in USER_DATABASE and USER_DATABASE[username] == password:
            print(f"\n[+] Login Successful! Welcome, {username}.")
            break
        else:
            failed_attempts += 1
            remaining_tries = max_attempts - failed_attempts
            print(f"[-] Invalid username or password.")

            if failed_attempts >= max_attempts:
                lockout_time = datetime.now()
                lockout_until = lockout_time + timedelta(seconds=lockout_duration_seconds)
                print(f"\n[!] ALERT: 5 consecutive failed attempts detected.")
                print(f"[!] Account locked at: {lockout_time.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                print(f"[-] Remaining attempts before account lockout: {remaining_tries}")

if __name__ == "__main__":
    login_system()
