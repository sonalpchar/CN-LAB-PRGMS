# TCP client: sends a file name to the server and prints the contents received
from socket import *

server_name = "127.0.0.1"
server_port = 12000
client_socket = socket(AF_INET, SOCK_STREAM)
client_socket.connect((server_name, server_port))

file_name = input("Enter the file name: ")
client_socket.send(file_name.encode())

print("\nFrom Server:\n")
while True:
    data = client_socket.recv(1024)
    if not data:
        break
    print(data.decode(), end="")
print()
client_socket.close()
