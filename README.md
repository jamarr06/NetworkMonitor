
# Network Monitor

## Project Overview

Network Monitor is a web-based network monitoring application that allows users to monitor device connectivity, network latency, and TCP port availability in real time.

The purpose of this project is to demonstrate computer networking concepts through a functional application that can detect network connectivity changes and monitor service availability.

## Screenshots

**Dashboard with all devices online**

![Dashboard with all devices online](screenshots/dashboard.png)

**Device detected as unreachable**

![Phone shown as unreachable](screenshots/unreachable.png)

**TCP port monitoring**

![TCP port monitoring table](screenshots/ports.png)

## Features

- Real-time network monitoring
- ICMP ping requests
- Network latency measurements
- Online and unreachable device detection
- TCP port monitoring
- Automatic refresh every 5 seconds
- Manual refresh option
- Access from multiple devices on the same network
- JSON API responses

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Python Socket Library
- PowerShell
- ICMP, TCP, and HTTP

## Project Structure

    NetworkMonitor/
        app.py
        requirements.txt
        README.md
        templates/
            index.html
        static/
            style.css

## Installation

1. Clone or download this repository.
   ```
   git clone https://github.com/jamarr06/NetowrkMonitor.git
   ```
3. Open the project folder in Visual Studio Code.
4. Install the required dependency:

    python -m pip install -r requirements.txt

5. Open app.py and update the device_list with the IP addresses of your own network devices.

6. Start the application:

    python app.py

7. Open the following address in your browser:

    http://127.0.0.1:5000/

## Access From Another Device

Connect another device to the same Wi-Fi network as the host computer.

Enter the host computer's IPv4 address followed by port 5000 in the browser.

Example:

    http://192.168.0.6:5000/

The IP address may vary depending on the network.

**Note:** The first time the server runs, Windows Firewall may ask whether to allow Python. Select **Private networks** and click **Allow** so other devices on the same Wi-Fi can connect.

## API Endpoints

- /api/devices - Returns device connectivity and latency.
- /api/ports - Returns TCP port availability.

## Testing

The application was successfully tested using a computer, Wi-Fi router, loopback address, and mobile phone.

Testing included:

- Device connectivity
- Device disconnection detection
- Network latency
- Successful TCP connections
- Failed TCP connections
- HTTP requests and responses
- Mobile browser access

## Limitations

- Device IP addresses are configured manually.
- Some devices may block ICMP requests.
- An unreachable device is not necessarily powered off.
- A failed TCP connection does not always indicate a closed port.
- Historical monitoring results are not stored.
- The Flask development server is intended for local testing.

## Future Improvements

- Automatic device discovery
- Network performance history
- Email notifications
- Database integration
- HTTPS security
- User authentication

## Responsible Use

Only monitor devices and test ports on networks that you own or have permission to access.

## Authors

Computer Networks Final Course Project
Team members:
Jamari Ramos
Daniella Rangel 
Professor:
Erik Enriquez

