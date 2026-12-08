# UDP client: requests a file from the server

import socket

HOST = "127.0.0.1"
PORT = 5001

filename = input("Enter file name: ")

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.settimeout(5)

client.sendto(filename.encode(), (HOST, PORT))

try:
    response, server_addr = client.recvfrom(65535)
    if response.startswith(b"OK\n"):
        content = response[3:]
        print("\nFile contents:")
        print(content.decode(errors="replace"))
    else:
        print(response.decode(errors="replace"))
except socket.timeout:
    print("Server did not respond (timeout).")
finally:
    client.close()
