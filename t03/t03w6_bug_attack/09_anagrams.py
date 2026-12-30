"""Bug Attack: Challenge 9 (Bonus) - Are my words anagrams? (term 3, week 6, debugging)."""

# Goal: check whether two words use exactly the same letters.
# Bug: upper and lower case letters are different characters, so "Silent" and
# "Listen" did not match.
# Fix: both words are converted with lower() before sorting.

def are_anagrams(word1, word2):
    word1_chars_sorted = sorted(word1.lower())
    word2_chars_sorted = sorted(word2.lower())
    sorted_word1 = "".join(word1_chars_sorted)
    sorted_word2 = "".join(word2_chars_sorted)
    return sorted_word1 == sorted_word2


print(are_anagrams("Silent", "Listen"))  # should be True
