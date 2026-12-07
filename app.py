from flask import Flask, render_template, jsonify
import subprocess
import socket
import platform
import re

app = Flask(__name__)


# Get the computer's local IP address
def get_local_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"


# Check device connectivity using ICMP ping
def check_device(ip):
    parameter = "-n" if platform.system() == "Windows" else "-c"

    try:
        result = subprocess.run(
            ["ping", parameter, "1", ip],
            capture_output=True,
            text=True,
            timeout=5
        )

        online = (
            result.returncode == 0
            and "TTL=" in result.stdout.upper()
        )

        latency = re.search(
            r"time[=<]\s*(\d+(?:\.\d+)?)\s*ms",
            result.stdout,
            re.IGNORECASE
        )

        return {
            "ip": ip,
            "status": "Online" if online else "Unreachable",
            "latency": latency.group(1) + " ms"
            if online and latency else "N/A"
        }

    except (OSError, subprocess.TimeoutExpired):
        return {
            "ip": ip,
            "status": "Unreachable",
            "latency": "N/A"
        }

# Check TCP port connectivity
def check_port(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(2)
            s.connect((ip, port))
            return "Open"

    except ConnectionRefusedError:
        return "Closed"

    except (TimeoutError, OSError):
        return "Unreachable or Filtered"


# TCP port monitoring API
@app.route("/api/ports")
def ports():
    port_list = [
        {
            "name": "Flask Web Server",
            "ip": "127.0.0.1",
            "port": 5000
        },
        {
            "name": "Test Port",
            "ip": "127.0.0.1",
            "port": 5001
        }
    ]

    results = []

    for item in port_list:
        item["status"] = check_port(
            item["ip"], item["port"]
        )
        results.append(item)

    return jsonify(results)
# Main dashboard
@app.route("/")
def home():
    return render_template("index.html")


# Network monitoring API
@app.route("/api/devices")
def devices():
    device_list = [
        {"name": "Local Computer", "ip": get_local_ip()},
        {"name": "Loopback", "ip": "127.0.0.1"},
        {"name": "Wi-Fi Router", "ip": "192.168.1.1"},
        {"name": "Mobile Phone", "ip": "192.168.0.3"}
    ]

    results = []

    for device in device_list:
        result = check_device(device["ip"])
        result["name"] = device["name"]
        results.append(result)

    return jsonify(results)


# Start the web server
if __name__ == "__main__":
    print("Network Monitoring Server Started")
    print("Local IP Address:", get_local_ip())

    app.run(host="0.0.0.0", port=5000, debug=False)