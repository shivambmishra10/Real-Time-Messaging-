import asyncio
import websockets

async def receive_message(websocket):
    try:
        async for message in websocket:
            print(f"\nReceived: {message}")
            print("Your message: ", end="", flush=True)
            
    except websockets.exceptions.ConnectionClosed:
        print("Connection closed. Stopping message reception.")

async def send_message(websocket):
    try:
        while True:
            message = await asyncio.get_event_loop().run_in_executor(None, input,"Your message: ")
            await websocket.send(message)
    except websockets.exceptions.ConnectionClosed:
        print("Connection closed. Stopping message sending.")

async def main():
    # connect to websocket server
    uri = "ws://localhost:8080"
    try:
        async with websockets.connect(uri) as websocket:
            print(f"Connected to server at {uri}")

            print("Type your message below:")
            await asyncio.gather(
                send_message(websocket),
                receive_message(websocket)
            )
    except ConnectionRefusedError:
        print(f"Failed to connect to server at {uri}")

asyncio.run(main())