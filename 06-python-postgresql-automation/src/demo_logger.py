from src.logger import get_logger


if __name__ == "__main__":
    logger = get_logger("test_logger")

    logger.info("Logger test started.")
    logger.warning("This is a warning test.")
    logger.error("This is an error test.")

    print("\nLogger test completed.")