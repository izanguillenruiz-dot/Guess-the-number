import socket
from game_logic import GameSession

HOST = "127.0.0.1"  #Localhost
PORT = 5000         #Door for my PC

#Using 'with' when the program finishes or fails the port will close automatically
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket: #We use IP directions like IPv4 and the protocol TCP
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f"Servidor escuchando en {HOST}:{PORT}...")

    conn, addr = server_socket.accept()
    with conn:
        print(f"Cliente conectado desde {addr}")