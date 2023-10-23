import logging
from imports.date import datetime

LOGGER = logging.getLogger("__root__")
LOGGER.setLevel(logging.INFO)
LOGGER.handlers = []
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
ch = logging.StreamHandler()
ch.setLevel(logging.INFO)
ch.setFormatter(formatter)
LOGGER.addHandler(ch)

def generateLoggerFile():
    global LOGGER
    date = str(datetime.today()).split(" ")[0]
    fh = logging.FileHandler("logs/logs_("+date+").log")
    fh.setLevel(logging.WARNING)
    fh.setFormatter(formatter)
    
    for handler in LOGGER.handlers:
        if type(handler)==type(fh):
            LOGGER.removeHandler(handler)
            LOGGER.addHandler(fh)
            LOGGER.info("new log file added...")

generateLoggerFile()