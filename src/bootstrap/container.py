import logging

from dependency_injector import containers, providers

from src.infrastructure.entrypoints.websocket import WebsocketServer


class Container(containers.DeclarativeContainer):
    server_logger = logging.getLogger('server')

    server = providers.Factory(WebsocketServer, '0.0.0.0', 8080, server_logger)


container = Container()
