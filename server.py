import socket
import threading
import logging
from crypto import decrypt_message

HOST = "0.0.0.0"
PORT = 5000

clients = []

logging.basicConfig(
    filename="logs/chat.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


def broadcast(message, sender):
    for client in clients:
        if client != sender:
            try:
                client.send(message)
            except:
                client.close()
                if client in clients:
                    clients.remove(client)


def handle_client(client, address):
    print(f"[+] Connected: {address}")

    while True:
        try:
            encrypted = client.recv(4096)

            if not encrypted:
                break

            try:
                decrypted = decrypt_message(encrypted.decode())
                print(f"{address}: {decrypted}")
                logging.info(f"{address}: {decrypted}")

            except Exception:
                print("Could not decrypt message.")

            broadcast(encrypted, client)

        except:
            break

    print(f"[-] Disconnected: {address}")

    if client in clients:
        clients.remove(client)

    client.close()


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)

    print(f"Server listening on {HOST}:{PORT}")

    while True:
        client, address = server.accept()

        clients.append(client)

        thread = threading.Thread(
            target=handle_client,
            args=(client, address),
            daemon=True
        )

        thread.start()


if __name__ == "__main__":
    start_server()
