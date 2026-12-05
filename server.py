import socket
from game_logic import GameSession

HOST = "127.0.0.1"  #Localhost
PORT = 5000         #Door for my PC

#Using 'with' when the program finishes or fails the port will close automatically
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket: #We use IP directions like IPv4 and the protocol TCP
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  #It is ver useful to use port 5000 when we finish a recent connection
    server_socket.bind((HOST, PORT)) #Associate the socket with the selected IP address and port
    server_socket.listen() #The server can receive calls in this port
    print(f"Server listen in {HOST}:{PORT}...")

    connection, address = server_socket.accept() #Return a new socket. connection is the private channel to talk and address is the IP direction
    with connection:
        print(f"Client conected from {address}")
        game = GameSession()

        while True:
            data = connection.recv(1024) #We receive the data with a maximun of 1024 bytes
            if not data: 
                break
            message = data.decode("utf-8").strip() #Decode de data
            parts = message.split() #Split de message

            if not parts:
                response = "ERROR Invalid command"
            elif parts[0] == "START":
                game.start()
                response = "OK"
            elif parts[0] == "GUESS" and len(parts) == 2:
                #If the client send GUESS 50 before a START there is not a secret number
                if game.secret_number is None:
                    response = "ERROR No active round"
                else:
                    #If the client sends something diferent that GUESS <int> we catch the error rather than letting the server crash   
                    try: 
                        response = game.guess(int(parts[1]))
                    except ValueError:
                        response = "ERROR Invalid input"
            elif parts[0] == "QUIT":
                #We include this conditional when the client enter "quit" before plays any round
                if game.best_score is not None:
                    summary = f"Your best score this session: {game.best_score} attempts"
                else:
                    summary = "Your best score this session: No rounds completed"                
                connection.sendall((summary + "\n").encode("utf-8"))
                break
            else:
                response = "ERROR Invalid command"

            connection.sendall((response + "\n").encode("utf-8"))
            