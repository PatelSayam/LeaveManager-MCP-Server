"""
Central logging configuration for Leave Manager MCP Server.
All modules should import logger from here.
"""

import logging
import sys

def setup_logger():
    logger = logging.getLogger("leave_manager")
    logger.setLevel(logging.INFO)

    handler = logging.StreamHandler(sys.stdout)

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s"
    )

    handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(handler)

    return logger


logger = setup_logger()
