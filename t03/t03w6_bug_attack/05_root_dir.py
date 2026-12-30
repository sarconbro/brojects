"""Bug Attack: Challenge 5 - Getting the root dir (term 3, week 6, debugging)."""

# Goal: get the first directory of a Linux path, e.g. usr from /usr/bin/data.
# Bug: the path starts with "/", so the first item after split("/") is an empty
# string, and index 0 returned nothing useful.
# Fix: changed the index from 0 to 1.

def path_root_dir(path):
    splitted = path.split("/")
    return splitted[1]


path = "/usr/bin/data"
print(path_root_dir(path))
