"""Files – live session 14.12.2026 (Term 3).

Instructor: Can Bozkurt
Introduction to file handling in Python: reading and writing files so that
data persists beyond a single program run.
"""


#%% 1 –

try: with open(r".\lololol", "r") as f: pass except FileNotFoundError: print("File not found")

import os
file_path = r"."
if not os.path.exists(file_path):
print("File not found")
elif not os.path.isfile(file_path):
print("This is not a file")
else:
with open(file_path, "r") as f: pass