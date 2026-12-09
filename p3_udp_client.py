# UDP client: sends a file name to the server and prints the contents received
from socket import *

server_name = "127.0.0.1"
server_port = 12000
client_socket = socket(AF_INET, SOCK_DGRAM)

file_name = input("Enter the file name: ")
client_socket.sendto(file_name.encode(), (server_name, server_port))

contents, server_address = client_socket.recvfrom(2048)
print("\nFrom Server:\n")
print(contents.decode())
client_socket.close()
