from socket import *
import ssl, base64

msg = '\r\n I love Computer Networks!'
endmsg = '\r\n.\r\n'

# Choose a mail server (e.g., Google mail server) and call it mailserver
mailserver = ('smtp.gmail.com', 587)  # Fill in start  Fill in end

# === Your account details (edit these) ===
sender = "reshmikag@gmail.com"
recipient = "rgotru33089@ucumberlands.edu"
username = "reshmikag@gmail.com"         # full address for most providers
app_password = "dubr jtwp tpza bdey" # e.g., Gmail App Password

# Create socket called clientSocket and establish a TCP connection with mailserver
# Fill in start
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect(mailserver)
# Fill in end

recv = clientSocket.recv(1024).decode()
print(recv)
if recv[:3] != '220':
    print('220 reply not received from server.')

# Send HELO/EHLO command and print server response.
heloCommand = 'EHLO Alice\r\n'
clientSocket.send(heloCommand.encode())
recv1 = clientSocket.recv(1024).decode()
print(recv1)
if recv1[:3] != '250':
    print('250 reply not received from server.')

# === Upgrade to TLS ===
clientSocket.send(b'STARTTLS\r\n')
recv_tls = clientSocket.recv(1024).decode()
print(recv_tls)
if recv_tls[:3] != '220':
    print('220 (ready to start TLS) not received.')

# Wrap the socket with SSL
context = ssl.create_default_context()
clientSocket = context.wrap_socket(clientSocket, server_hostname=mailserver[0])

# EHLO again (required after STARTTLS)
clientSocket.send(b'EHLO Alice\r\n')
print(clientSocket.recv(1024).decode())

# === Authenticate using AUTH LOGIN (base64-encoded) ===
clientSocket.send(b'AUTH LOGIN\r\n')
print(clientSocket.recv(1024).decode())

clientSocket.send(base64.b64encode(username.encode()) + b'\r\n')
print(clientSocket.recv(1024).decode())

clientSocket.send(base64.b64encode(app_password.encode()) + b'\r\n')
auth_resp = clientSocket.recv(1024).decode()
print(auth_resp)
if auth_resp[:3] not in ('235',):  # 235 = Authentication successful
    print('Authentication failed or not accepted.')

# Send MAIL FROM command and print server response.
# Fill in start
mail_from = f"MAIL FROM:<{sender}>\r\n"
clientSocket.send(mail_from.encode())
print(clientSocket.recv(1024).decode())
# Fill in end

# Send RCPT TO command and print server response.
# Fill in start
rcpt_to = f"RCPT TO:<{recipient}>\r\n"
clientSocket.send(rcpt_to.encode())
print(clientSocket.recv(1024).decode())
# Fill in end

# Send DATA command and print server response.
# Fill in start
clientSocket.send(b"DATA\r\n")
print(clientSocket.recv(1024).decode())
# Fill in end

# Send message data.
# Fill in start
subject = "Test email from raw SMTP client"
headers = (
    f"From: {sender}\r\n"
    f"To: {recipient}\r\n"
    f"Subject: {subject}\r\n"
)
clientSocket.send((headers + "\r\n" + msg + "\r\n").encode())
# Fill in end

# Message ends with a single period.
# Fill in start
clientSocket.send(endmsg.encode())
print(clientSocket.recv(1024).decode())
# Fill in end

# Send QUIT command and get server response.
# Fill in start
clientSocket.send(b"QUIT\r\n")
print(clientSocket.recv(1024).decode())
clientSocket.close()
# Fill in end
