import socket

# Create a TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to the server at localhost on port 80
client_socket.connect(("localhost", 80))

# Receive data (up to newline)
data = b""
while not data.endswith(b"\n"):
    chunk = client_socket.recv(1024)
    if not chunk:
        break
    data += chunk

# Decode and print the received message
print("The day is", data.decode().strip())

# Close the socket
client_socket.close()
