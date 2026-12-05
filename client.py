import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((HOST, PORT)) #We connect the client to the server using the samen host and port
    print("Connected to the server")

    #Start the first round automatically
    client_socket.sendall("START\n".encode("utf-8"))
    response = client_socket.recv(1024).decode("utf-8").strip()
    print(f"Server says: {response}")

    if response == "OK":
        print("New round started. Guess a number between 0 and 500 (type 'quit' to exit)")

    while True:
        user_input = input("Enter your guess: ").strip()

        #If the user wants to finish the game, he just need to enter quit
        if user_input.lower() == "quit":
            client_socket.sendall("QUIT\n".encode("utf-8"))
            summary = client_socket.recv(1024).decode("utf-8").strip() #We recieve the message
            print(summary)
            print("Goodbye")
            break

        #Send the guess using our protocol
        client_socket.sendall(f"GUESS {user_input}\n".encode("utf-8")) #We send the guess enconding the data
        response = client_socket.recv(1024).decode("utf-8").strip() #We receive the responde decoding the data

        if response == "TOO_LOW":
            print("The number is higher")
        elif response == "TOO_HIGH":
            print("The number is lower")
        elif response.startswith("CORRECT"):
            parts = response.split()
            attempts = parts[1]
            best = parts[2]
            print(f"Correct! You found it in {attempts} attempts. Best score: {best} attempts.")

            play_again = input("Play again? (y/n): ").strip().lower()
            if play_again == "y":
                client_socket.sendall("START\n".encode("utf-8"))
                client_socket.recv(1024) #We receive "OK"
                print("\nNew round started. Guess a number between 0 and 500")
            else: #play_again == n
                client_socket.sendall("QUIT\n".encode("utf-8"))
                summary = client_socket.recv(1024).decode("utf-8").strip() #We recieve the message
                print(summary)
                print("Thanks for playing")
                break
        elif response.startswith("ERROR"):
            print(f"Invalid input ({response})")
        else:
            print(f"Server says: {response}")