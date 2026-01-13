# realTimeMessage_Websocket

Simple WebSocket peer chat example 

Overview
- This repository contains small Python scripts that demonstrate WebSocket-based real-time messaging between peers and local clients.
- Files: `client1.py`, `client2.py`, `server.py` (use whichever matches your setup).

What this project demonstrates
- How a WebSocket server accepts connections and performs the WebSocket handshake.
- How a script can act both as a server (accept incoming browser/JS clients) and as a client (connect to a peer WebSocket server) simultaneously.
- A basic message forwarding pattern: messages from local clients are broadcast locally and forwarded to the peer; messages arriving from the peer are broadcast locally but not forwarded back (to avoid loops).

Dependencies
- Python 3.8+
- `websockets` package

Install
```bash
python3 -m pip install websockets
```

Concept: WebSocket handshake (brief)
- WebSocket upgrades a normal HTTP connection to a persistent, full-duplex connection.
- Client (browser or any WS client) sends an HTTP request with headers like:
  - `Upgrade: websocket`
  - `Connection: Upgrade`
  - `Sec-WebSocket-Key: <random-base64>`
  - `Sec-WebSocket-Version: 13`
- Server responds with status `101 Switching Protocols` and includes `Upgrade: websocket`, `Connection: Upgrade`, and `Sec-WebSocket-Accept: <base64>`.
- `Sec-WebSocket-Accept` is computed by taking the client's `Sec-WebSocket-Key`, appending the GUID `258EAFA5-E914-47DA-95CA-C5AB0DC85B11`, computing the SHA-1, then base64-encoding the hash. This verifies the server accepted the request and completes the handshake.
- Once handshake completes, both sides can exchange WebSocket frames until one side closes.

How `websockets` and the provided scripts use the handshake
- The `websockets` library implements the WebSocket protocol (including the handshake) for you. You do not need to manually parse HTTP headers or compute `Sec-WebSocket-Accept`.
- A server created via `websockets.serve(handler, host, port)` waits for incoming TCP connections, performs the handshake on accepted connections, and then calls `handler(websocket, path)` with an object that can `send()` and `recv()` messages.
- A client created via `websockets.connect(uri)` performs the client-side handshake automatically and returns a connected `websocket` object you can await for messages from the remote server.

How the example scripts work (high-level)
- Each script runs a WebSocket server on a chosen port (for example, `client1.py` on port `1400`, `client2.py` on port `1500`).
- Each script also tries to connect to the other script's server using `websockets.connect()` in a background task. That outgoing connection performs a handshake to the peer server.
- When a message arrives from a local client:
  - Broadcast it to all connected local clients.
  - Forward it to the peer server via the outgoing client connection (if connected).
- When a message arrives from the peer server (incoming on the outgoing connection):
  - Broadcast it to local clients, but do not forward it back to the peer (to avoid message echo loops).
