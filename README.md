# 🛡️ Basic Network Sniffer

A Python-based network packet sniffer built using **Scapy** to capture and analyze live network traffic. The application extracts useful packet information such as IP addresses, transport protocols, ports, payload size, and timestamps, making it a practical introduction to packet analysis and network monitoring.

This project was developed as part of the **CodeAlpha Cyber Security Internship**.

---

##  Features

* Capture live network packets
* Display source and destination IP addresses
* Identify transport layer protocols (TCP, UDP, ICMP)
* Display source and destination ports
* Show packet payload length
* Display packet timestamp
* Number each captured packet for easier analysis

---

##  Technologies Used

* Python 3
* Scapy
* Ubuntu Linux
* VMware Workstation Pro

---

##  Prerequisites

Before running the project, ensure you have:

* Python 3 installed
* Scapy installed
* Administrator (root) privileges
* Ubuntu/Linux environment (recommended)

---

##  Installation

Clone the repository:

```bash
git clone https://github.com/ShazilNaseem/CodeAlpha_BasicNetworkSniffer.git
```

Navigate to the project folder:

```bash
cd CodeAlpha_BasicNetworkSniffer
```

Install the required dependencies:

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

## Screenshots

### Screenshot 1
![Network Sniffer Output 1](screenshots/sniffer_output.png)

### Screenshot 2
![Network Sniffer Output 2](screenshots/sniffer_output1.png)

### Screenshot 3
![Network Sniffer Output 3](screenshots/sniffer_output2.png)

---

##  Project Structure

```
CodeAlpha_BasicNetworkSniffer/
│── screenshots/
│── sniffer.py
│── requirements.txt
│── README.md
│── .gitignore
```

---

##  Sample Output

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

##  Learning Outcomes

Through this project, I gained practical experience with:

* Network packet analysis
* TCP/IP fundamentals
* Transport layer protocols
* Packet sniffing using Scapy
* Basic network traffic analysis
* Working with Linux networking tools

---

## Author

**Shazil Naseem**

GitHub: https://github.com/ShazilNaseem

Developed as part of the **CodeAlpha Cyber Security Internship**.
