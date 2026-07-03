import logging
from pathlib import Path


class LoggerFactory:
    """Creates and configures application loggers."""

    @staticmethod
    def create(
        name: str = "gpg",
        level: int = logging.INFO,
        log_file: Path | None = None,
    ) -> logging.Logger:

        logger = logging.getLogger(name)

        if logger.handlers:
            return logger

        logger.setLevel(level)

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
        )

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(console_handler)

        if log_file is not None:
            log_file.parent.mkdir(parents=True, exist_ok=True)

            file_handler = logging.FileHandler(
                log_file,
                encoding="utf-8",
            )
            file_handler.setFormatter(formatter)

            logger.addHandler(file_handler)

        logger.propagate = False

        return logger