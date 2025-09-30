import logging
from logging.config import dictConfig
from app.infrastructure.config.settings import get_settings

settings = get_settings()

def setup_logging():
    dictConfig({
        'version': 1,
        'formatters': {
            'default': {
                'format': '[%(asctime)s] %(levelname)s in %(module)s: %(message)s',
            }
        },
        'handlers': {
            'console': {
                'class': 'logging.StreamHandler',
                'formatter': 'default',
                'level': settings.LOG_LEVEL
            },
            'file': {
                'class': 'logging.FileHandler',
                'filename': 'app.log',
                'formatter': 'default',
                'level': settings.LOG_LEVEL
            }
        },
        'root': {
            'level': settings.LOG_LEVEL,
            'handlers': ['console', 'file']
        }
    })
