import socket

# Create UDP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Message to send (empty, as in your Java code)
message = ""

# Send data to server
server_address = ("localhost", 9876)
client_socket.sendto(message.encode(), server_address)

# Receive response
data, _ = client_socket.recvfrom(1024)
print("The Message is", data.decode())

# Close socket
client_socket.close()
