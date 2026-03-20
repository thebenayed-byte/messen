import socket
import threading
import os

# Render fournit le port via la variable d'environnement
PORT = int(os.environ.get("PORT", 5000))
HOST = "0.0.0.0"  # écouter toutes les interfaces

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
pseudos = []

def broadcast(message):
    for client in clients:
        client.send(message)

def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            if client in clients:
                index = clients.index(client)
                client.close()
                pseudo = pseudos[index]
                clients.remove(client)
                pseudos.remove(pseudo)
                broadcast(f"{pseudo} a quitté le chat".encode())
            break

def receive():
    print(f"Serveur lancé sur {HOST}:{PORT}")
    while True:
        client, address = server.accept()
        print(f"Connecté avec {address}")
        client.send("PSEUDO".encode())
        pseudo = client.recv(1024).decode()
        pseudos.append(pseudo)
        clients.append(client)
        broadcast(f"{pseudo} a rejoint le chat".encode())
        thread = threading.Thread(target=handle, args=(client,))
        thread.start()

if __name__ == "__main__":
    receive()