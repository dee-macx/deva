import numpy as np

ip_log= np.array([
  "192.168.1.10","10.0.0.5","192.168.1.10","192.168.1.10",
  "10.0.0.5","172.16.0.2","203.0.113.12","198.51.100.7",
  "203.0.113.12","198.51.100.7","198.51.100.7","10.0.0.5",
  "198.51.100.7","203.0.113.45","203.0.113.45","198.51.100.7",
  "192.0.2.1","192.0.2.1","192.0.2.1","192.168.1.10"
])

unique_ips, counts = np.unique(ip_log, return_counts=True)

for ip, c in zip(unique_ips, counts):
    print(f"{ip}: {c} times")

suspects = unique_ips[counts > 2]
if len(suspects):
    print("\nPossible brute force attacks:", ", ".join(suspects))
else:
    print("\nNo suspects found.")