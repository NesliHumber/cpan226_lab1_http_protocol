# Student name: Neslihan Ustaoglu
# Student ID: N01734911
# CPAN-226 Lab 1 - HTTP/1.1 Client with HTTPS (follows 301 redirect)
# Uses ssl.wrap_socket() to connect to port 443 and get 200 OK response

import socket
import ssl

server_name = 'gaia.cs.umass.edu'
server_port = 443  # Changed to HTTPS port

# 1. Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Wrap socket with SSL/TLS for HTTPS
context = ssl.create_default_context()
client_socket = context.wrap_socket(client_socket, server_hostname=server_name)

# 3. Connect to HTTPS server (port 443)
client_socket.connect((server_name, server_port))

# 4. Send HTTP GET request over encrypted TLS connection
request = "GET /kurose_ross/interactive/index.php HTTP/1.1\r\nHost: gaia.cs.umass.edu\r\n\r\n"

# 5. Encode and send
client_socket.send(request.encode())

# 6. Receive response
response = b""
while True:
    data = client_socket.recv(4096)
    if not data:
        break
    response += data

# 7. Decode and print
print(response.decode('utf-8', errors='ignore'))

# 8. Close secure connection
client_socket.close()
