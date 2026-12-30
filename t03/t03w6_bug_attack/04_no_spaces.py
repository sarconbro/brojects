"""Bug Attack: Challenge 4 - No Spaces (term 3, week 6, debugging)."""

# Goal: remove all spaces from a text.
# Bug: at every space, new_text = char replaced the text collected so far.
# Fix: spaces are now skipped with continue. Also corrected the spelling of the
# parameter (sentence).

def text_with_no_spaces(sentence):
    new_text = ""
    for char in sentence:
        if char == " ":
            continue
        new_text += char
    return new_text


text = "New Document"
print(text_with_no_spaces(text))
