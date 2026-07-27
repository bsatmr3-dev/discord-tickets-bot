"""
نظام السجلات | Logging System
"""

import logging
import logging.handlers
from typing import Optional
from config import BotConfig, LOGS_DIR


def get_logger(name: str) -> logging.Logger:
    """
    احصل على logger | Get or create a logger
    
    Args:
        name: اسم Logger | Logger name
        
    Returns:
        logging.Logger: Logger instance
    """
    logger = logging.getLogger(name)

    # Skip if already configured
    if logger.handlers:
        return logger

    # Set level
    logger.setLevel(getattr(logging, BotConfig.LOG_LEVEL))

    # Create formatters
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, BotConfig.LOG_LEVEL))
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler
    file_handler = logging.handlers.RotatingFileHandler(
        BotConfig.LOG_FILE,
        maxBytes=10485760,  # 10MB
        backupCount=5,
    )
    file_handler.setLevel(getattr(logging, BotConfig.LOG_LEVEL))
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger
