"""Logging – live session 16.12.2026 (Term 3).

Instructor: Karl Miklautz
Keeping track of what happens in Python programs: using log levels to
follow normal flow, spot potential problems early and identify serious
errors more easily.
"""

#%% 1 –

import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


logging.basicConfig(level=logging.ERROR,
                   format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    filename='app.log'
                    )

logging.info('Hallo Logging Welt!')
logging.warning('User hat einen Nullwert gewählt')

try:
    result = 1/0
except Exception as e:
    logging.error(f'{e}')