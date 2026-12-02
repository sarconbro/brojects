import random
import statistics


movies = {
    "The Shawshank Redemption": 9.5,
    "Pulp Fiction": 8.8,
    "The Room": 3.6,
    "The Godfather": 9.2,
    "The Godfather: Part II": 9.0,
    "The Dark Knight": 9.0,
    "12 Angry Men": 8.9,
    "Everything Everywhere All At Once": 8.9,
    "Forrest Gump": 8.8,
    "Star Wars: Episode V": 8.7
}


def list_movies(movies):
    print(f'\n{len(movies)} movies in total')
    for movie, rating in movies.items():
        print(f'{movie}: {rating}')


def add_movie(movies):
    new_movie = input('\nPlease enter the movie you want to add: ')
    new_rating = float(input('Whats your rating from 1-10? '))
    movies[new_movie] = new_rating


def delete_movies(movies):
    delete_movie = input('\nPlease enter the movie you want to delete: ')
    if delete_movie in movies:
        del movies[delete_movie]
    else:
        print(f'\nSorry, {delete_movie} is not in the Database')


def update_movies(movies):
    update_movie = input('\nPlease enter the movie you want to update: ')
    if update_movie in movies:
        update_rating = float(input('\nWhats your new rating from 1-10? '))
        movies[update_movie] = update_rating
    else:
        print(f'\nSorry, {update_movie} is not in the Database.')


def stats(movies):
    ratings = movies.values()

    results = {
        'Average rating': sum(ratings) / len(ratings),
        'Median rating': statistics.median(ratings),
    }
    print()

    for stat, result in results.items():
        print(f'{stat}: {result}')

    best_rating = max(ratings)
    for movie, rating in movies.items():
        if rating == best_rating:
            print(f'Best movie(s): {movie}, {rating}')

    worst_rating = min(ratings)
    for movie, rating in movies.items():
        if rating == worst_rating:
            print(f'Worst movie(s): {movie}, {rating}')


def get_random_movie(movies):
    random_movie = random.choice(list(movies))
    print(f'\n{random_movie}: {movies[random_movie]}')


def search_movie(movies):
    query = input('\nEnter part of the movie name: ')
    found = False
    print()
    for movie in movies:
        if query.lower() in movie.lower():
            print(f'{movie}, {movies[movie]}')
            found = True

    if not found:
        print(f'\nNo movies found by "{query}".')


def movies_sorted_by_rating(movies):
    print()
    movies_by_rating = []
    for movie, rating in movies.items():
        movies_by_rating.append((rating, movie))
    movies_by_rating.sort(reverse=True)
    for rating, movie in movies_by_rating:
        print(f'{movie}, {rating}')


def print_menu():
    print('''

Menu:
1. List movies
2. Add movie
3. Delete movie
4. Update movie
5. Stats
6. Random movie
7. Search movie
8. Movies sorted by rating

''')


def main():
    print('\n********** My Movies Database **********')

    dispatch = {
        '1': list_movies,
        '2': add_movie,
        '3': delete_movies,
        '4': update_movies,
        '5': stats,
        '6': get_random_movie,
        '7': search_movie,
        '8': movies_sorted_by_rating
    }

    while True:
        print_menu()
        choice = input('Enter choice (1-8): ')
        if choice in dispatch:
            dispatch[choice](movies)
        else:
            print('Please try again.')
        input('\nPress any button to continue.')


if __name__ == "__main__":
    main()
