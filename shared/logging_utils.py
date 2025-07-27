import logging
import os
from datetime import datetime

# Create a logs folder if it doesn't exist
LOG_DIR = os.path.join(os.path.dirname(__file__), "..", "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# Log file name (rotates daily)
log_file = os.path.join(LOG_DIR, f"agent_log_{datetime.now().strftime('%Y-%m-%d')}.log")

# Configure the logger
logging.basicConfig(
    level=logging.INFO,  # INFO, DEBUG, WARNING, ERROR
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),    # Save logs to file
        logging.StreamHandler()           # Also print to console
    ]
)

# Create a logger instance
logger = logging.getLogger("AgentLogger")

def log_info(message: str):
    """Log an info-level message"""
    logger.info(message)

def log_warning(message: str):
    """Log a warning message"""
    logger.warning(message)

def log_error(message: str, exc: Exception = None):
    """Log an error message with optional exception details"""
    if exc:
        logger.error(f"{message} | Exception: {exc}")
    else:
        logger.error(message)

def log_audit(action: str, user: str = "system"):
    """Log an audit trail entry for important agent actions"""
    logger.info(f"[AUDIT] User: {user} | Action: {action}")
