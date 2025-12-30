from abc import ABC, abstractmethod


class EntrypointInterface(ABC):
    @abstractmethod
    async def run(self) -> None:
        pass
