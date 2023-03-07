import logging

import loggers
from log_helper import do_something_wrong

# must be the first
logging.basicConfig(
    format="%(asctime)s  %(levelname)s:%(message)s",
    datefmt="%m/%d/%Y %I:%M:%S",
    filename="./example.log",
    filemode="w",
    encoding="utf-8",
    level=logging.DEBUG,
)

var = "Hey"

logging.debug(" %s This message should go to the log file", var)
logging.info("So should this")
logging.warning("And this, too")
logging.error("And non-ASCII stuff, too, like Øresund and Malmö")


logger = loggers.get_logger(__name__)

# Logs
logger.debug("A debug message")
logger.info("An info message")
do_something_wrong()
