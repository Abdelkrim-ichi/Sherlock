# app/config/logger.py

import logging

def setup_logging():
    """
    Configuration globale du logger.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

setup_logging()
