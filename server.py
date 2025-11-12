import asyncio
import json
import websockets
from game import Game

PORT = 8765
TICK_RATE = 1 / 60  # 60 FPS

connected = set()
game = Game(640, 480)

async def broadcast_state():
    """Send game state from the Game instance to all connected clients."""
    if connected:
        msg = json.dumps(game.get_state())
        await asyncio.gather(*(ws.send(msg) for ws in connected))

async def handle_client(ws):
    """Receive inputs from frontend."""
    connected.add(ws)
    try:
        async for msg in ws:
            data = json.loads(msg)
            # Expect messages like {"player":1,"input":"up"}
            player_id = data.get("player")
            direction = data.get("input")
            if player_id and direction:
                game.set_player_input(player_id, direction)
    finally:
        connected.remove(ws)

async def game_loop():
    """Main loop for physics + broadcasting."""
    while True:
        game.update()
        await broadcast_state()
        await asyncio.sleep(TICK_RATE)

async def main():
    async with websockets.serve(handle_client, "0.0.0.0", PORT):
        print(f"Server running on ws://localhost:{PORT}")
        await game_loop()

if __name__ == "__main__":
    asyncio.run(main())
