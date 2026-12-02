# Async TCP Chat Room

A basic multi-client TCP chat room built with Python's raw `socket` module and `asyncio`

## How It Works

* **Non-blocking sockets:** Uses `setblocking(False)` with `asyncio` tasks so a single thread handles multiple clients concurrently.
* **Newline framing (`\n`):** Buffers incoming bytes per client and splits on `\n` to prevent split or merged TCP packets.
* **Live server log & broadcast:** Prints every incoming message in the server terminal and relays it to all other connected clients.

## Quick Start

you can change the commands in the project.toml under the project scripts if you want !!

1. **Start the server:**
   ```bash
   uv run server
   ```

2. **Connect clients** (open 2+ separate terminals):
   ```bash
   uv run client
   ```

Type any message and press **Enter** to chat. Press `Ctrl+C` to disconnect.