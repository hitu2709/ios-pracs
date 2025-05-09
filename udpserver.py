import socket
import random

# List of days
days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

# Create UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(("0.0.0.0", 9876))

print("UDP server is up and listening on port 9876...")

while True:
    # Receive data from client
    data, client_address = server_socket.recvfrom(1024)
    # Choose random day
    response = random.choice(days)
    # Send response back to client
    server_socket.sendto(response.encode(), client_address)
