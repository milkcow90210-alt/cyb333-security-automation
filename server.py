import socket

HOST = "127.0.0.1"
PORT = 9999

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)

    print(f"Server listening on {HOST}:{PORT}")

    conn, addr = server.accept()
    print(f"Connected by {addr}")

    try:
        while True:
            data = conn.recv(1024)
            if not data:
                print("Client disconnected.")
                break

            message = data.decode()
            print(f"Client says: {message}")

            reply = f"Server received: {message}"
            conn.send(reply.encode())

            if message.lower() == "bye":
                print("Closing connection...")
                break

    except Exception as e:
        print(f"Server error: {e}")

    finally:
        conn.close()
        server.close()
        print("Server shut down cleanly.")

if __name__ == "__main__":
    main()
    