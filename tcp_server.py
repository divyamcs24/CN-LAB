# TCP server: sends the contents of a requested file to the client

import socket
import os

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("TCP server waiting for a connection...")
conn, addr = server.accept()
print("Connected by:", addr)

filename = conn.recv(1024).decode().strip()

if os.path.isfile(filename):
    with open(filename, "rb") as file:
        data = file.read()
    conn.sendall(b"OK\n" + data)
else:
    conn.sendall(b"ERROR: File not found")

conn.close()
server.close()
