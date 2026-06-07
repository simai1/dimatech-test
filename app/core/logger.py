import logging
import sys
from datetime import datetime, timedelta, timezone

from colorlog import ColoredFormatter

from app.core.config import settings


def utc3_time(*args):
    return (
        datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=3))).timetuple()
    )


logger = logging.getLogger("app")
logger.setLevel(logging.DEBUG if settings.NODE_ENV != "production" else logging.INFO)

formatter = ColoredFormatter(
    "%(log_color)s%(levelname)s:%(reset)s     [%(asctime)s]    %(message)s",
    log_colors={
        "DEBUG": "cyan",
        "INFO": "light_green",
        "WARNING": "yellow",
        "ERROR": "red",
        "CRITICAL": "bold_red",
    },
    reset=True,
    datefmt="%Y-%m-%d %H:%M:%S",
)

formatter.converter = utc3_time

console_handler = logging.StreamHandler(sys.stdout)
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)
