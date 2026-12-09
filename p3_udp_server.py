# UDP server: receives a file name from the client and sends back the file contents
from socket import *

server_port = 12000
server_socket = socket(AF_INET, SOCK_DGRAM)
server_socket.bind(("", server_port))
print("The server is ready to receive")

file_name, client_address = server_socket.recvfrom(2048)
file_name = file_name.decode()
print("Client requested file:", file_name)
try:
    with open(file_name, "r") as f:
        contents = f.read()
    server_socket.sendto(contents.encode(), client_address)
except FileNotFoundError:
    server_socket.sendto(f"File '{file_name}' not found on server".encode(), client_address)
server_socket.close()
