import socket
import random

# List of days
days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

# Create a TCP server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to port 80 (may require admin privileges; consider using 8080 instead)
server_socket.bind(("0.0.0.0", 80))
server_socket.listen()

print("TCP server listening on port 80...")

while True:
    client_socket, client_address = server_socket.accept()
    print(f"Connection from {client_address}")

    # Choose a random day and send it
    message = random.choice(days) + "\n"
    client_socket.sendall(message.encode())

    client_socket.close()
