# 04_logging_rotation.py
# Covers the slides: "Handlers" and "RotatingFileHandler"
#
# Handler types listed on the slides: [12]
#   StreamHandler        => console
#   FileHandler          => file
#   RotatingFileHandler  => rotates files
#   SMTPHandler          => email
# Full list: https://docs.python.org/3/library/logging.handlers.html

import logging
from logging.handlers import RotatingFileHandler

logger = logging.getLogger("rotating_demo")
logger.setLevel(logging.INFO)

# RotatingFileHandler config straight from the slide: [12]
#   maxBytes    -> when app.log passes this size, it "rotates"
#   backupCount -> how many old files to keep (app.log.1, app.log.2, app.log.3)
handler = RotatingFileHandler(
    'app.log',
    maxBytes=2000,     # rotate once the file exceeds ~2000 bytes
    backupCount=3,     # keep 3 backups: app.log.1, .2, .3
)
handler.setFormatter(
    logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
)
logger.addHandler(handler)

# Write lots of messages so the file grows past 2000 bytes and ROTATES.
for i in range(2000):
    logger.info(f"Log entry number {i} — writing until the file rotates!")

print("Done! Look for: app.log, app.log.1, app.log.2, app.log.3")
print("The oldest entries roll off; only the newest 4 files are kept.")
