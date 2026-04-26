import socket

HOST = "127.0.0.1"
PORT = 9999

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))
        print(f"Connected to server at {HOST}:{PORT}")

        while True:
            message = input("Enter a message (type 'bye' to quit): ")
            client.send(message.encode())

            response = client.recv(1024)
            print(f"Server response: {response.decode()}")

            if message.lower() == "bye":
                print("Disconnecting from server...")
                break

    except ConnectionRefusedError:
        print("Error: Could not connect. The server is not running.")
    except Exception as e:
        print(f"Client error: {e}")
    finally:
        client.close()
        print("Client closed cleanly.")

if __name__ == "__main__":
    main()
    