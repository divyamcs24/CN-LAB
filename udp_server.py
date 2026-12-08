# UDP server: sends the contents of a requested file to the client

import socket
import os

HOST = "127.0.0.1"
PORT = 5001

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print("UDP server waiting for a request...")
message, client_addr = server.recvfrom(1024)
filename = message.decode().strip()

if os.path.isfile(filename):
    with open(filename, "rb") as file:
        data = file.read()
    response = b"OK\n" + data
else:
    response = b"ERROR: File not found"

server.sendto(response, client_addr)
server.close()
