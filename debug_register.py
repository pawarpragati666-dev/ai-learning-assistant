import requests
import time

BASE_URL = "http://127.0.0.1:5000"

print("Waiting for app to start...")
time.sleep(2)

print("--- TESTING REGISTRATION ---")
data = {
    "username": "debug_user_1",
    "email": "debug1@example.com",
    "password": "password123"
}

try:
    print(f"Sending POST to {BASE_URL}/register with data: {data}")
    response = requests.post(f"{BASE_URL}/register", data=data, allow_redirects=True)
    print(f"Response Status Code: {response.status_code}")
    print(f"Response URL: {response.url}")
    
    if "/login" in response.url:
        print("SUCCESS: Redirected to login page.")
        if "Registration successful" in response.text:
             print("SUCCESS: Flash message found.")
        else:
             print("WARNING: Flash message NOT found (could be consumed or issue with template).")
    elif "/register" in response.url:
        print("FAILURE: Redirected back to register page (Validation error?).")
        # Try to find error in text
        if "Username already exists" in response.text:
            print("INFO: Username already exists.")
    else:
        print(f"UNKNOWN: Redirected to {response.url}")

except Exception as e:
    print(f"EXCEPTION: {e}")
