#!/usr/bin/env python3

import smtplib
import socket
from email.message import EmailMessage

# Mesh mail server hostname
MAIL_SERVER = "mail.mesh.local"
MAIL_PORT = 587

# User information
SENDER = "private@mesh.local"
RECIPIENT = "confidential@mesh.local"
#replace above fields with appropriate addresses

# Message
msg = EmailMessage()
msg["From"] = SENDER
msg["To"] = RECIPIENT
msg["Subject"] = "Hello over the mesh"
msg.set_content(
    "This email was sent entirely over the local mesh network."
)

def check_mesh_connection():
    try:
        socket.gethostbyname(MAIL_SERVER)
        print("[+] Mesh mail server found")
        return True
    except socket.error:
        print("[-] Mail server unavailable")
        return False


def send_email():
    try:
        with smtplib.SMTP(MAIL_SERVER, MAIL_PORT) as server:
            server.starttls()

            # If authentication is enabled:
            # server.login("alice", "password")

            server.send_message(msg)

        print("[+] Message sent")

    except Exception as e:
        print(f"[-] Failed: {e}")


if __name__ == "__main__":
    if check_mesh_connection():
        send_email()