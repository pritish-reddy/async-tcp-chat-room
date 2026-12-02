import asyncio
import socket
import sys

HOST = "127.0.0.1"
PORT = 9000


async def receive_messages(sock: socket.socket) -> None:
    loop = asyncio.get_running_loop()
    buf = bytearray()
    while True:
        data = await loop.sock_recv(sock, 1024)
        if not data:
            print("\nServer disconnected.")
            break
        buf.extend(data)
        while b"\n" in buf:
            line, _, rest = buf.partition(b"\n")
            buf = bytearray(rest)
            print(line.decode())


async def send_messages(sock: socket.socket) -> None:
    loop = asyncio.get_running_loop()
    while True:
        line = await asyncio.to_thread(sys.stdin.readline)
        if not line:
            break
        await loop.sock_sendall(sock, line.encode())


async def main() -> None:
    loop = asyncio.get_running_loop()
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setblocking(False)
    await loop.sock_connect(sock, (HOST, PORT))

    recv_task = asyncio.create_task(receive_messages(sock))
    send_task = asyncio.create_task(send_messages(sock))

    try:
        await asyncio.wait(
            [recv_task, send_task],
            return_when=asyncio.FIRST_COMPLETED,
        )
    finally:
        recv_task.cancel()
        send_task.cancel()
        sock.close()


def run():
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nDisconnected.")


if __name__ == "__main__":
    run()
