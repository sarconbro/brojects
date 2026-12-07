"""While loops – live session 26.11.2026 (Term 2).

Instructor: Fares Ben Halima
Session: Iterating patterns with Lists

Exercises: even number, four odd numbers, restaurant menu, e-mail check.
"""

# %% 1 – Finde heraus, wann ein Benutzer eine gerade Zahl eingibt
# Aufgabe:
# Schreibe ein Programm, das den Benutzer wiederholt auffordert, eine Zahl
# einzugeben. Beende das Programm, wenn der Benutzer eine gerade Zahl
# eingibt.

number = -1
while number % 2 != 0:
    number = int(input('Please enter a number to find out if it is even: '))


# %% 1 – Alternative mit while True und break

while True:
    user_input = int(input('Enter a number: '))
    if user_input % 2 == 0:
        break
    print('Work on that rookie numbers!')


# %% 2 – Vier ungerade Zahlen
# Aufgabe:
# Schreibe ein Programm, das den Benutzer wiederholt auffordert, Zahlen
# einzugeben. Beende das Programm, wenn der Benutzer genau 4 ungerade
# Zahlen eingegeben hat.

odd_counter = 0
while odd_counter < 4:
    number = int(input('Give in a number: '))
    if number % 2 != 0:
        odd_counter += 1
print('You gave in four odd numbers')


# %% 3 – Restaurantmenü-Bestellung
# Aufgabe:
# Ein Restaurantmenü enthält nur 3 Artikel: Fisch, Pommes und Brot.
# Schreibe ein Programm, das den Benutzer wiederholt auffordert, eine
# Bestellung aufzugeben. Beende das Programm und gib eine Nachricht aus,
# die sagt „Bestellung erfolgreich aufgegeben“, sobald der Benutzer einen
# der 3 Artikel auf dem Menü eingibt.

menu = ['Fisch', 'Pommes', 'Brot']
order = ''
while order not in menu:
    order = input('Wat willse? ')
print('Bestellung erfolgreich aufgegeben')


# %% Bonus – Benutzername umwandeln
# Aufgabe:
# Schreibe ein Programm, das den Benutzer wiederholt nach seiner
# E-Mail-Adresse fragt. Beende das Programm, wenn die E-Mail-Adresse
# gültig ist. Beispiele: user123@mail.com oder user123@mail.net.
# - Der E-Mail-Präfix muss mindestens 5 Zeichen lang sein, z. B. user123.
# - Muss das @-Symbol enthalten.
# - Die Domain muss z. B. mail.net oder mail.com sein.

while True:
    email = input('Type in Email pls! ')
    if '@' in email and '.' in email.split('@')[-1]:
        username = email.split('@')[0]
        print(f'Email correct, your username is: {username}')
        break
    print('Email not correct, try again')
