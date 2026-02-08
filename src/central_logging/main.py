#from central_logging.logging_config import get_logger
from .logging_config import get_logger
logger = get_logger("main")

logger.info("Inside main")
logger.warning("warning message")