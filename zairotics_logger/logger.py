import logging
import os
from datetime import datetime

def get_logger(log_file="app.log"):
    
    # Create logger
    logger = logging.getLogger("ZairoticsLogger")
    logger.setLevel(logging.DEBUG)

    # Avoid duplicate logs
    if not logger.handlers:

        # Create logs folder if not exists
        if not os.path.exists("logs"):
            os.makedirs("logs")

        # File handler
        file_handler = logging.FileHandler(f"logs/{log_file}")
        file_handler.setLevel(logging.DEBUG)

        # Log format
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)

        # Add handler
        logger.addHandler(file_handler)

    return logger