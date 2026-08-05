import time

def brute_force_pin(secret_pin: str):
    """
    Simulates a brute-force attack on a 4-digit PIN (0000 - 9999).
    Prints each attempt, total attempts, and total elapsed time.
    """
    # Pad secret PIN to ensure valid comparison
    secret_pin = str(secret_pin).zfill(4)
    
    attempts = 0
    start_time = time.time()
    
    print(f"[*] Starting brute-force attack on target PIN...")
    print("-" * 40)
    
    for number in range(10000):
        # Format number as a 4-digit string with leading zeros
        current_attempt = f"{number:04d}"
        attempts += 1
        
        print(f"[Attempt {attempts}] Testing PIN: {current_attempt}")
        
        if current_attempt == secret_pin:
            end_time = time.time()
            elapsed_time = end_time - start_time
            
            print("-" * 40)
            print(f"[+] SUCCESS: Secret PIN cracked!")
            print(f"[+] Target PIN : {current_attempt}")
            print(f"[+] Total Attempts : {attempts}")
            print(f"[+] Time Elapsed   : {elapsed_time:.4f} seconds")
            return current_attempt

    print("[-] Brute-force completed. No match found.")
    return None

if __name__ == "__main__":
    # Predefined secret PIN (Change this to test different values)
    SECRET_PIN = "0842"
    brute_force_pin(SECRET_PIN)
