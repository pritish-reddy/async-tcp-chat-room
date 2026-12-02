import asyncio
import socket

HOST = "127.0.0.1"
PORT = 9000

clients: set[socket.socket] = set()


async def handle_client(conn: socket.socket) -> None:
    loop = asyncio.get_running_loop()
    addr = conn.getpeername()
    clients.add(conn)
    print(f"[+] {addr[0]}:{addr[1]} joined | Online: {len(clients)}")

    buf = bytearray()
    try:
        while True:
            data = await loop.sock_recv(conn, 1024)
            if not data:
                break
            buf.extend(data)
            while b"\n" in buf:
                line, _, rest = buf.partition(b"\n")
                buf = bytearray(rest)
                formatted = f"[{addr[1]}] {line.decode('utf-8', errors='replace')}"
                print(formatted)
                msg = (formatted + "\n").encode("utf-8")
                for other in list(clients):
                    if other is not conn:
                        try:
                            await loop.sock_sendall(other, msg)
                        except OSError:
                            pass
    except ConnectionResetError:
        pass
    finally:
        clients.discard(conn)
        conn.close()
        print(f"[-] {addr[0]}:{addr[1]} left | Online: {len(clients)}")


async def main() -> None:
    loop = asyncio.get_running_loop()
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    server.setblocking(False)

    print(f"Async server running on {HOST}:{PORT}...")
    try:
        while True:
            conn, _ = await loop.sock_accept(server)
            conn.setblocking(False)
            asyncio.create_task(handle_client(conn))
    finally:
        server.close()

def run():
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    run()
