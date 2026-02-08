
import logging
from logging.handlers import RotatingFileHandler
import os

# reusable logger
def get_logger(
    name,
    log_file="application.log",
    level=logging.INFO
):
    
    try:
        # Ensuring 'logs' directory exists
        os.makedirs("logs", exist_ok=True)
    except Exception as e:
        # If directory creation fails, fallback to basic console logging
        logging.basicConfig(level=logging.INFO)
        logging.error(f"Failed to create logs directory: {e}")

    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Avoiding  multiple handlers if logger already exists
    if logger.handlers:
        return logger

    # Defining log format
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | "
        "%(filename)s:%(lineno)d | %(message)s"
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)  
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler with rotation
    try:
        file_handler = RotatingFileHandler(
            os.path.join("logs", log_file),
            maxBytes=5 * 1024 * 1024,  # 5 MB
            backupCount=3
        )
        file_handler.setFormatter(formatter)
        file_handler.setLevel(level)  
        logger.addHandler(file_handler)
    except Exception as e:
        logger.warning(f"Failed to create file handler: {e}")

    return logger



