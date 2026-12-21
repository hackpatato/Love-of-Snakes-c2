# Love of Snakes c2
- A simple Windows C2 (command and control) system written in Python. It utilizes HTTP 1.1 and TLS protocols, and leverages a PowerShell runner.
- *Note: It may contain some errors.*
## Legal Disclaimer
- read `DISCLAIMER.md`

### logo

![logo](logo.svg)

## for build

### for tls
```
openssl req -x509 -newkey rsa:2048 -nodes \
  -keyout key.pem -out cert.pem -days 365 \
  -subj "/CN=127.0.0.1" \
  -addext "subjectAltName=IP:127.0.0.1"
```
and
```
cd server
server.py
```

