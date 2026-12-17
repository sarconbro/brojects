# 01_logging_basics.py
# No print() — instead, log application

import logging

# basicConfig sets up the root logger. level=INFO means INFO and above
logging.basicConfig(level=logging.DEBUG)

# --- The five logging levels from the slides (lowest -> highest) ---
logging.debug("DEBUG: Detailed info for debugging purposes.")     # filtered out (below INFO)
logging.info("INFO: General information about program flow.")     # shown
logging.warning("WARNING: Something unexpected happened.")        # shown
logging.error("ERROR: A serious problem occurred.")               # shown
logging.critical("CRITICAL: The program may not be able to continue.")  # shown

# Notice DEBUG did NOT appear because we set the threshold to INFO.
# Levels are used to CATEGORIZE and FILTER messages. [12]

print("\n(Try changing level=logging.INFO to level=logging.DEBUG to see the DEBUG line!)")
