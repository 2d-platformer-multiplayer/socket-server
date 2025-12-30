import asyncio

from src.bootstrap.container import container
from src.config.logging import setup_logging


async def main() -> None:
    await container.server().run()


if __name__ == '__main__':
    setup_logging()
    asyncio.run(main())
