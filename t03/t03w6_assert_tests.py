"""Unit tests with assert: second_occurrence (term 3, week 6, debugging)."""

#%% Second occurrence
# The function `second_occurrence` gets a list and an item, and returns the index
# of the second occurrence of the item. If not found, it returns `None`.
# Write 5 assert tests to check it. Try to find at least 3 problems with output.
# If you would like, you can also fix the function to pass all of the tests.


def second_occurrence(list_items, item):
    """Return the index of the second occurrence of item, else None."""
    first_found = False                  # Merker: erster Treffer schon gesehen?
    for i in range(len(list_items)):     # ab Index 0, sonst fehlt das erste Element
        if list_items[i] == item:
            if first_found:
                return i                 # zweiter Treffer → sofort zurück
            first_found = True           # erster Treffer → nur merken
    return None                          # Schleife fertig, kein zweiter Treffer


# ---- automated unit tests ----

# 1. Normalfälle: zweiter Treffer wird gefunden
assert second_occurrence([1, 2, 3, 2], 2) == 3
assert second_occurrence(["apple", "berry", "clown", "berry"], "berry") == 3
assert second_occurrence([-1, -2, 3, -2], -2) == 3           # negative Zahlen
assert second_occurrence([1, "apple", 2, None, 2], 2) == 4   # gemischte Typen

# 2. Grenzfälle: Position der Treffer
assert second_occurrence([2, 22, 3, 2], 2) == 3   # erster Treffer bei Index 0
assert second_occurrence([7, 7], 7) == 1          # Treffer direkt nebeneinander
assert second_occurrence([1, 1, 1, 1], 1) == 1    # mehr als 2 Treffer → der zweite zählt

# 3. Kein zweiter Treffer → None
assert second_occurrence([], 2) is None, "Empty list"
assert second_occurrence([1, 2, 3, 4], 2) is None, "Only one occurrence"
assert second_occurrence([1, 2, 3, 4], 5) is None, "No occurrence"

# 4. Vergleich mit == genau betrachtet
assert second_occurrence(["Berry", "berry"], "berry") is None   # Groß ≠ klein
assert second_occurrence([None, 1, None], None) == 2            # None als Item geht auch
assert second_occurrence([1, True], 1) == 1                     # Achtung: True == 1 ist wahr!

# 5. Andere Datentypen mit Index
assert second_occurrence("banana", "a") == 3   # String: jedes Zeichen hat einen Index

print("All tests passed!")
