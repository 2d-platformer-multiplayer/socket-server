from logging import Logger

from websockets import ServerConnection, serve
from websockets.exceptions import ConnectionClosedError, ConnectionClosedOK

from src.infrastructure.interfaces.entrypoint import EntrypointInterface
from src.presentation.websocket.router import WebsocketRouter


class WebsocketServer(EntrypointInterface):
    def __init__(self, host: str, port: int, logger: Logger) -> None:
        self._server_coroutine = serve(self._handler, host, port)
        self._server = None
        self._router = WebsocketRouter()
        self._logger = logger

    async def run(self) -> None:
        self._logger.info('Websocket сервер запущен')
        self._server = await self._server_coroutine
        await self._server.wait_closed()

    async def _handler(self, ws: ServerConnection) -> None:
        try:
            async for message in ws:
                await self._router.handle(message)
        except ConnectionClosedOK:
            self._logger.info('Вышел')
        except ConnectionClosedError:
            self._logger.warning('Вышел с ошибкой')
