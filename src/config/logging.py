import logging.config
import os

LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'default': {
            'format': '[%(asctime)s] [%(levelname)s] %(name)s: %(message)s',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'default',
        },
        'server_file': {
            'class': 'logging.FileHandler',
            'formatter': 'default',
            'filename': 'logs/server.log',
        },
    },
    'loggers': {
        'server': {
            'handlers': ['console', 'server_file'],
            'level': 'DEBUG',
        },
    },
}


def setup_logging() -> None:
    os.makedirs('logs', exist_ok=True)
    logging.config.dictConfig(LOGGING_CONFIG)
