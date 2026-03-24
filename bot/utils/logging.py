import logging
import os
import sys
from logging.handlers import RotatingFileHandler

from bot.core.config import settings


def setup_logging_base_config() -> None:
    log_file = settings.LOG_FILE_PATH

    if not os.path.isabs(log_file):
        project_root = os.path.abspath(os.path.join(sys.path[0], os.pardir))
        log_file = os.path.join(project_root, log_file)

    log_directory = os.path.dirname(log_file)
    os.makedirs(log_directory, exist_ok=True)

    logging.basicConfig(
        level=logging.DEBUG if settings.DEBUG else logging.INFO,
        format="%(asctime)s - %(levelname)s - %(filename)s:%(lineno)d - %(funcName)s() - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            RotatingFileHandler(log_file, maxBytes=5 * 1024 * 1024, backupCount=2),
            logging.StreamHandler(),
        ],
    )
