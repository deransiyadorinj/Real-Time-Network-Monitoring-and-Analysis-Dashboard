import pyshark
import csv
from collections import Counter

capture = pyshark.FileCapture('network_capture.pcapng')

total_packets = 0
tcp_count = 0
udp_count = 0
icmp_count = 0

source_ips = Counter()
destination_ips = Counter()

with open('packet_log.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Source IP', 'Destination IP', 'Protocol'])

    for packet in capture:
        total_packets += 1

        try:
            src_ip = packet.ip.src
            dst_ip = packet.ip.dst
            protocol = packet.highest_layer

            print(f"{src_ip} -> {dst_ip} | {protocol}")

            writer.writerow([src_ip, dst_ip, protocol])

            source_ips[src_ip] += 1
            destination_ips[dst_ip] += 1

            if protocol == "TCP":
                tcp_count += 1
            elif protocol == "UDP":
                udp_count += 1
            elif protocol == "ICMP":
                icmp_count += 1

        except:
            pass

capture.close()

print("\n========== NETWORK STATISTICS ==========")
print("Total Packets Captured :", total_packets)
print("TCP Packets            :", tcp_count)
print("UDP Packets            :", udp_count)
print("ICMP Packets           :", icmp_count)

print("\n========== TOP 5 SOURCE IPs ==========")
for ip, count in source_ips.most_common(5):
    print(f"{ip} : {count} packets")

print("\n====== TOP 5 DESTINATION IPs ======")
for ip, count in destination_ips.most_common(5):
    print(f"{ip} : {count} packets")

print("\nPacket data saved to packet_log.csv")