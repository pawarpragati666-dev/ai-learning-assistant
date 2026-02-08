import requests
import time

BASE_URL = "http://127.0.0.1:5000"

print("Waiting for app to start...")
time.sleep(2)

print("--- TESTING AUTO-LOGIN REGISTRATION ---")
# Use a new user
username = f"autologin_user_{int(time.time())}"
data = {
    "username": username,
    "email": f"{username}@example.com",
    "password": "password123"
}

try:
    print(f"Sending POST to {BASE_URL}/register with data: {data}")
    response = requests.post(f"{BASE_URL}/register", data=data, allow_redirects=True)
    
    print(f"Response URL: {response.url}")
    
    if "/dashboard" in response.url:
        print("SUCCESS: Redirected to dashboard (Auto-login worked).")
        if f"Welcome, {username}" in response.text:
             print("SUCCESS: Found welcome message on dashboard.")
        else:
             print("WARNING: Did not find welcome message (check template).")
    elif "/login" in response.url:
         print("FAILURE: Redirected to login page (Auto-login failed).")
    else:
        print(f"UNKNOWN: Redirected to {response.url}")
        print(response.text[:200])

except Exception as e:
    print(f"EXCEPTION: {e}")
