import logging
from pathlib import Path


LOG_DIR = Path(__file__).resolve().parent.parent / "logs" # Define the logs directory path

LOG_DIR.mkdir(exist_ok=True) # Create the logs directory if it doesn't exist

LOG_FILE = LOG_DIR / "automation.log" # Define the log file path


def get_logger(name: str) -> logging.Logger:
    ''' Returns a logger instance with the specified name. If a logger with the same name already exists, it returns the existing logger. Otherwise, it creates a new logger with a file handler and a console handler. The log messages are formatted to include the timestamp, log level, logger name, and message. The log file is stored in the "logs" directory. '''
    logger = logging.getLogger(name) # Get a logger instance with the specified name

    # Check if the logger already has handlers to avoid adding duplicate handlers
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger