from scapy.all import sniff
from scapy.layers.inet import IP

def process_packet(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = packet[IP].proto

        print(f"Source: {src_ip}")
        print(f"Destination: {dst_ip}")
        print(f"Protocol: {protocol}")
        print("-" * 30)

print("Real-Time Monitoring Started...")
sniff(prn=process_packet, store=False)