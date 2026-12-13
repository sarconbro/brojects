
"""In-depth: choosing the right data structure (Term 3, week 1)."""


# %% Classwork 1 – Struktur für Filmdaten
# Aufgabe:
# Choose the best Python structure to store movie data.
#
# The data:
# The Shawshank Redemption (1994), Director: Frank Darabont,
#     Actors: Tim Robbins, Morgan Freeman, Bob Gunton
# The Godfather (1972), Director: Francis Ford Coppola,
#     Actors: Marlon Brando, Al Pacino, James Caan
#
# Pick a structure that makes sense for this kind of data. Create a mockup in
# Python – just a variable with the 2 movies. No full program needed.


movies = [
    {   "title" : "The Shawshank Redemption",
        "year" : 1994,
        "director" : "Frank Darabont",
        "actors" : ["Tim Robbins", "Morgan Freeman", "Bob Gunton"],
        'imdb_rank' : 9.9,
    },
    {   "title" : "The Godfather",
        "year" : 1972,
        "director" : "Francis Ford Coppola",
        "actors" : ["Marlon Brando", "Al Pacino", "James Caan"],
        'imdb_rank' : 9,
    },
]

top10 = movies[:10]
for movie in top10:
    print(movie['title'])

#for movie in movies:


# %% Classwork 2 – get_title_by_rank und get_rank_by_title
# Aufgabe:
# In the file imdb250.py, you'll find our custom movie data stored as a list
# of dictionaries.
# 1. Write a function get_title_by_rank(rank)
#    – it should receive a rank number and return the movie title.
# 2. Write a function get_rank_by_title(title)
#    – it should receive a movie title and return its rank.
#
# Think about it: Which function was more efficient? Why?
#
# Bonus: Refactor the structure to make the second function more efficient
# (getting the rank by title). You can discuss or implement an alternative
# structure that's better suited for title-based lookups!

from t03.imdb250 import top250movies

def get_title_by_rank(rank):
    for movie in top250movies:
        if movie['rank'] == rank:
            print(movie['title'])


get_title_by_rank(10)

def get_rank_by_title(title):
    for movie in top250movies:
        if movie['title'] == title:
            print(movie['rank'])



get_rank_by_title('12 Angry Men')
get_rank_by_title('The Shawshank Redemption')