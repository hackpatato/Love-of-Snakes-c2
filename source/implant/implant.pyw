from httpx._models import Response
import httpx
import subprocess

#httpx
BASE_URL = "https://127.0.0.1:8443" #change this 

with httpx.Client(verify="cert.pem", timeout=60.0) as client:
    r = client.get(f"{BASE_URL}/inputss")
    r.raise_for_status()
    inputss = r.json()
    Parameterz = inputss["parameter:"]
    commandz = inputss["Powershell command"]

#command run
    result = subprocess.run(
        ["powershell", "-NoProfile", "-Command", f"{Parameterz} {commandz}"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    #send
if result.returncode == 0:
    data3 = result.stdout
else: 
    data3 = result.stderr

data3save = data3

sendme = client.post(f"{BASE_URL}/data3save", json={"data3save": data3})

sendme.raise_for_status()



