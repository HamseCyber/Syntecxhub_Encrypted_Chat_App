import socket
import threading
from crypto import encrypt_message, decrypt_message

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))


def receive_messages():
    while True:
        try:
            encrypted = client.recv(4096)

            if not encrypted:
                break

            message = decrypt_message(encrypted.decode())
            print(f"\nReceived: {message}")

        except Exception:
            print("Connection closed.")
            break


threading.Thread(target=receive_messages, daemon=True).start()

print("Connected to chat server.")
print("Type your messages below.\n")

while True:
    message = input("> ")

    if message.lower() == "exit":
        break

    encrypted = encrypt_message(message)
    client.send(encrypted.encode())

client.close()
