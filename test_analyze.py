import requests

url = "http://127.0.0.1:5000/analyze"
data = {"url": "https://www.trustpilot.com/review/example.com"}  # Replace with a real URL if needed

try:
    response = requests.post(url, json=data)
    print("Status Code:", response.status_code)
    print("Response:", response.text)
except Exception as e:
    print("Error:", e)