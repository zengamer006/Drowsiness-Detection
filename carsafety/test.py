import urllib.request

url = "http://10.104.66.134/jpg"   # paste your IP here

print(f"Testing: {url}")
try:
    resp = urllib.request.urlopen(url, timeout=5)
    data = resp.read()
    print(f"SUCCESS — received {len(data)} bytes")
    print("Camera stream is working!")
except Exception as e:
    print(f"FAILED: {e}")
    print("ESP32-CAM is not reachable at this IP")
