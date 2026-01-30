# Student name: Neslihan Ustaoglu
# Student ID: N01734911
# CPAN-226 Lab 1 - HTTP Socket Client
# Connects to gaia.cs.umass.edu:80 and sends manual HTTP/1.1 GET request

from socket import *

server_name = 'gaia.cs.umass.edu'
server_port = 80

# 1. Create TCP socket (IPv4, stream)
# Hint: Use AF_INET for IPv4 and SOCK_STREAM for TCP
client_socket = socket(AF_INET, SOCK_STREAM)

# 2. Connect to web server on port 80 (HTTP)
client_socket.connect((server_name, server_port))

# 3. Prepare the HTTP request
# HTTP/1.1 GET request with required Host header and CRLF line endings
# \r\n = carriage return + line feed (required by HTTP/1.1 spec)
# Double \r\n\r\n = end of headers signal
request = "GET /kurose_ross/interactive/index.php HTTP/1.1\r\nHost: gaia.cs.umass.edu\r\n\r\n"

# 4. Send the request
# Encode to bytes and send over TCP socket
client_socket.send(request.encode())

# 5. Receive the response
# We read up to 4096 bytes
response = client_socket.recv(4096)

# 6. Decode bytes to string and print the result
print(response.decode())

# 7. Close TCP connection
client_socket.close()
