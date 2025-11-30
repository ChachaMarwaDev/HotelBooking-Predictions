import logging

logger = logging.getLogger(__name__)

logging.basicConfig(
    filename='loginfo.log',
    encoding='utf-8',
    format='%(asctime)s: %(levelname)s: %(message)s',
    datefmt='%Y.%m.%d %I:%M:%S %p',
    level=logging.DEBUG
)

