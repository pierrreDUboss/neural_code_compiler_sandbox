import requests

payload = {
    "language": "python",
    "code": "print('This is a neural code compiler sandbox')"
}

resp = requests.post("http://localhost:8000/execute", json=payload)
print(resp.json())