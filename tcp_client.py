# TCP client: requests a file from the server

import socket

HOST = "127.0.0.1"
PORT = 5000

filename = input("Enter file name: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
client.sendall(filename.encode())

response = b""
while True:
    chunk = client.recv(4096)
    if not chunk:
        break
    response += chunk

client.close()

if response.startswith(b"OK\n"):
    content = response[3:]
    print("\nFile contents:")
    print(content.decode(errors="replace"))
else:
    print(response.decode(errors="replace"))
