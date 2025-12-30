import asyncio

from websockets import ServerConnection

from src.presentation.interfaces.broadcaster import BroadcasterInterface


class WebsocketBroadcaster(BroadcasterInterface):
    async def broadcast_data_to_client(self, connection: ServerConnection, msg: str) -> None:
        await connection.send(msg)

    async def broadcast_data_to_all(self, msg: str, connections: list[ServerConnection]) -> None:
        await asyncio.gather(*[connection.send(msg) for connection in connections])
