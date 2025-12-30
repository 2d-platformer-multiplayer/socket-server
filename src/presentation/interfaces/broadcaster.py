from abc import ABC, abstractmethod


class BroadcasterInterface(ABC):
    @abstractmethod
    async def broadcast_data_to_client(self, connection, msg: str) -> None:
        pass

    @abstractmethod
    async def broadcast_data_to_all(self, msg: str, connections: list) -> None:
        pass
