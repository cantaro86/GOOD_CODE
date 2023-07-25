import loggers


def do_something_wrong():
    logger = loggers.get_logger(__name__)
    try:
        var = 1 / 0
        return var
    except ZeroDivisionError:
        # logger.error("yo yo error")
        logger.exception("Division by zero")
