import logging
import sys
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path

def setup_logging(log_name: str) -> None:
    log_dir = Path(__file__).resolve().parent / "logs"
    log_dir.mkdir(exist_ok = True)

    file_handler = TimedRotatingFileHandler(

        log_dir / f"{log_name}.log",
        when = "MIDNIGHT",
        interval = 1,
        backupCount = 10,
        encoding = "utf-8",
    )

    logging.basicConfig(
        level = logging.INFO,
        format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers = [
            logging.StreamHandler(sys.stdout),
            file_handler,
        ]
    )

logging.getLogger("pika").setLevel(logging.WARNING)
logging.getLogger("watchfiles").setLevel(logging.WARNING)