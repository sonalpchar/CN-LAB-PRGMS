# TCP server: receives a file name from the client and sends back the file contents
from socket import *

server_port = 12000
server_socket = socket(AF_INET, SOCK_STREAM)
server_socket.bind(("", server_port))
server_socket.listen(1)
print("The server is ready to receive")

while True:
    connection_socket, addr = server_socket.accept()
    file_name = connection_socket.recv(1024).decode()
    print("Client requested file:", file_name)
    try:
        with open(file_name, "r") as f:
            contents = f.read()
        connection_socket.send(contents.encode())
    except FileNotFoundError:
        connection_socket.send(f"File '{file_name}' not found on server".encode())
    connection_socket.close()
    break
