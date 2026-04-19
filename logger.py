"""Logger con colores para faq-rag-bot."""
import logging
from rich.logging import RichHandler
from rich.console import Console
from rich.theme import Theme

_THEME = Theme({
    "logging.level.info":     "bold cyan",
    "logging.level.warning":  "bold yellow",
    "logging.level.error":    "bold red",
    "logging.level.critical": "bold white on red",
    "logging.level.debug":    "dim white",
    "success":   "bold green",
})

console = Console(theme=_THEME)
_loggers: dict[str, logging.Logger] = {}


def get_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """Obtener un logger con colores para faq-rag-bot."""
    if name in _loggers:
        return _loggers[name]

    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.propagate = False

    if not logger.handlers:
        handler = RichHandler(
            console=console,
            rich_tracebacks=True,
            markup=True,
            show_path=False,
            show_time=True,
        )
        handler.setLevel(level)
        logger.addHandler(handler)

    _loggers[name] = logger
    return logger
