from loguru import logger
from pathlib import Path

log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)

logger.add(
    "logs/project.log",
    rotation="5 MB",
    retention=5,
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
)