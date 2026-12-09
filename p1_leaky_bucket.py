# Congestion control using the Leaky Bucket algorithm

bucket_capacity = int(input("Enter bucket capacity (bytes): "))
output_rate = int(input("Enter output (leak) rate per second (bytes): "))
n = int(input("Enter number of seconds / packet arrivals: "))

packets = []
for i in range(n):
    packets.append(int(input(f"Enter size of packet arriving at second {i + 1}: ")))

stored = 0
print("\nSec\tArrived\tStored\tDropped\tSent\tRemaining")
sec = 0
while sec < n or stored > 0:
    arrived = packets[sec] if sec < n else 0
    dropped = 0
    if stored + arrived > bucket_capacity:
        dropped = stored + arrived - bucket_capacity     # bucket overflow
        stored = bucket_capacity
    else:
        stored += arrived
    sent = min(output_rate, stored)                       # leak at constant rate
    stored -= sent
    sec += 1
    print(f"{sec}\t{arrived}\t{stored + sent}\t{dropped}\t{sent}\t{stored}")

print("\nAll packets processed. Bucket is empty.")
