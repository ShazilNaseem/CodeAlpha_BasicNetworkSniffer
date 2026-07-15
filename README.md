# Basic Network Sniffer

## Overview

This project is a Python-based network packet sniffer developed using the **Scapy** library. It captures live network packets and displays useful information about each packet to help understand network communication and protocol behavior.

This project was developed as part of the **CodeAlpha Cyber Security Internship**.

---

## Features

- Capture live network packets
- Display Source IP Address
- Display Destination IP Address
- Detect Protocol (TCP, UDP, ICMP)
- Display Source and Destination Ports
- Display Payload Length
- Display Packet Timestamp
- Number each captured packet

---

## Technologies Used

- Python 3
- Scapy
- Ubuntu Linux
- VMware Workstation Pro

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/CodeAlpha_BasicNetworkSniffer.git
```

2. Move into the project directory:

```bash
cd CodeAlpha_BasicNetworkSniffer
```

3. Install the required package:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the program with administrator privileges:

```bash
sudo python3 sniffer.py
```

---

## Sample Output

```
Packet #1
Time             : 2026-07-15 15:05:20
Source IP        : 192.168.60.128
Destination IP   : 34.160.144.191
Protocol         : TCP
Source Port      : 53421
Destination Port : 443
Payload Length   : 517 bytes
```

---

## Learning Outcomes

This project helped me understand:

- Network packet analysis
- TCP/IP fundamentals
- Transport layer protocols
- Packet sniffing using Scapy
- Basic network traffic analysis

---

## Author

Developed as part of the **CodeAlpha Cyber Security Internship**.
