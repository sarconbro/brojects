# 02_logging_format_and_file.py
# Covers the slides: "Formatting" and "Logging to file"

import logging

# --- Formatting (from the slides) ---
# Add context to each message: time, logger name, level, and the message. [12]
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    # --- Logging to file (from the slides) ---
    # Instead of printing to the console, write logs into a file. [12]
    filename='app.log',
    filemode='w',   # 'w' overwrites each run; use 'a' to append
)

logging.info("This will be logged in a file.")     # from the slide example [12]
logging.warning("A formatted warning, written to app.log.")
logging.error("Errors get timestamped and saved too.")

print("Done! Open 'app.log' to see the formatted log messages.")
