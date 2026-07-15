from scapy.all import sniff, Raw
from scapy.layers.inet import IP, TCP, UDP, ICMP
from datetime import datetime

packet_count = 0


def packet_callback(packet):
    global packet_count
    packet_count += 1

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "=" * 70)
    print(f"Packet #{packet_count}")
    print(f"Time             : {timestamp}")

    if packet.haslayer(IP):
        print(f"Source IP        : {packet[IP].src}")
        print(f"Destination IP   : {packet[IP].dst}")

        protocol = "Other"

        if packet.haslayer(TCP):
            protocol = "TCP"
            print(f"Protocol         : {protocol}")
            print(f"Source Port      : {packet[TCP].sport}")
            print(f"Destination Port : {packet[TCP].dport}")

        elif packet.haslayer(UDP):
            protocol = "UDP"
            print(f"Protocol         : {protocol}")
            print(f"Source Port      : {packet[UDP].sport}")
            print(f"Destination Port : {packet[UDP].dport}")

        elif packet.haslayer(ICMP):
            protocol = "ICMP"
            print(f"Protocol         : {protocol}")

        if packet.haslayer(Raw):
            payload = packet[Raw].load
            print(f"Payload Length   : {len(payload)} bytes")

            try:
                print(f"Payload Preview  : {payload[:30].decode(errors='ignore')}")
            except:
                print("Payload Preview  : Binary Data")

        else:
            print("Payload Length   : No Payload")

    else:
        print("Non-IP Packet")

    print("=" * 70)


print("=" * 70)
print("        BASIC NETWORK SNIFFER - CODEALPHA")
print("=" * 70)
print("Capturing 10 packets...\n")

sniff(prn=packet_callback, count=10)

print("\nPacket capture completed successfully.")
