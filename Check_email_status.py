import time
import random

print("EMAIL OPEN TRACKER")
print("-------------------\n")

tracking_id = random.randint(10000, 999999)

print(f"Tracking ID: {tracking_id}")
print("\nWaiting for email to be opened...\n")

time.sleep(3)

print("Email Opened!")
print("Time: 10:42 AM")
print("Device: Chrome Browser")