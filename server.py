import asyncio
import websockets

connnected_client = set()

async def handler(websocket):
    #Register client
    connnected_client.add(websocket)
    print(f"New client connected: {websocket.remote_address}")

    try:
        async for message in websocket:
            print(f"Received:{message}")

            # send this message to all connected clients
            for client in connnected_client:
                if client != websocket:
                    await client.send(f"Message from {websocket.remote_address}: {message}")
    except websockets.exceptions.ConnectionClosed:
        print(f"Client disconnected: {websocket.remote_address}")
    finally:
        # Unregister client
        connnected_client.remove(websocket) 
async def main():
    async with websockets.serve(handler,"localhost",8080):
        print("WebSocket server started at ws://localhost:8080")
        await asyncio.Future()  # run forever
asyncio.run(main())