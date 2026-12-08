# Congestion control using Leaky Bucket Algorithm

bucket_size = int(input("Enter bucket capacity: "))
output_rate = int(input("Enter output rate: "))
n = int(input("Enter number of packets: "))

bucket = 0

for i in range(n):
    packet = int(input(f"Enter packet {i + 1} size: "))

    if bucket + packet <= bucket_size:
        bucket += packet
        print("Packet accepted")
    else:
        print("Packet dropped (Bucket overflow)")

    sent = min(bucket, output_rate)
    bucket -= sent

    print("Packets sent:", sent)
    print("Packets remaining:", bucket)

# Send any packets left in the bucket
while bucket > 0:
    sent = min(bucket, output_rate)
    bucket -= sent
    print("Packets sent:", sent)
    print("Packets remaining:", bucket)

print("All packets processed")
