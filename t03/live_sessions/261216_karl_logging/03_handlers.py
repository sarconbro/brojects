# 03_logging_two_handlers.py
# Covers the slides: "Loggers, handlers, formatters" and "Complex Example"
#
# Task from the slides:
#   - write short debug messages to the console
#   - write detailed info messages to info.log

import logging

# ---------------------------------------------------------------
# LOGGER 1: console logger -> short debug messages, NO timestamp.
# ---------------------------------------------------------------
console_logger = logging.getLogger("console")
console_logger.setLevel(logging.DEBUG)
console_logger.propagate = False          # don't pass up to the root logger

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)   # handler level: DEBUG and up
console_handler.setFormatter(logging.Formatter('>> [%(levelname)s] %(message)s'))
console_logger.addHandler(console_handler)

# ---------------------------------------------------------------
# LOGGER 2: file logger -> detailed info messages, WITH timestamp.
# ---------------------------------------------------------------
file_logger = logging.getLogger("file")
file_logger.setLevel(logging.DEBUG)
file_logger.propagate = False

file_handler = logging.FileHandler("info.log")
file_handler.setLevel(logging.INFO)       # handler level: INFO and up (drops DEBUG)
file_handler.setFormatter(logging.Formatter(
    '%(asctime)s | %(name)s | %(levelname)-8s | %(message)s'
))
file_logger.addHandler(file_handler)

# --- Try it out ---
# Each message goes to ONE logger only; the handler level does the separating.

console_logger.debug("Short debug msg -> CONSOLE only.")   # console handler = DEBUG -> shown
file_logger.debug("This DEBUG goes to the file logger, but its handler level "
                  "(INFO) drops it.")                       # filtered out by handler level
file_logger.info("Detailed info msg -> FILE only (saved to info.log).")  # written

print("\nConsole shows ONLY the debug line; info.log contains ONLY the info line.")
print("The DEBUG sent to the file logger was dropped by that handler's INFO level.")
