"""Dictionaries – live session 01.12.2026 (Term 2).

Instructor: Thomas Sonntag
https://app.masterschool.com/campus/notion/1d29418319f3801d8125cb85201a0d54
"""


# %% Übung 1: Kino-Manager 🍿
# Aufgabe:
# Du erstellst ein Programm für ein Kino und musst ein Dictionary erstellen, um
# die Filme und deren Ticketpreise zu speichern.

# 1. Erstelle ein Dictionary namens `movies_prices`, bei dem die Schlüssel die
#    Filmtitel und die Werte die Ticketpreise sind. Verwende diese Filme:
#    `"Inception" (12), "Avatar" (15), "Moana" (8)`
# 2. Füge einen neuen Film deiner Wahl mit einem Preis hinzu.
# 3. Ändere den Preis von **"Inception"** auf 10.
# 4. Drucke nur die Filmtitel.
# 5. Drucke das vollständige Menü in einer lesbaren Weise, z. B. `"Inception -
#    $10"`. (Hinweis: Verwende ein `f-string`)

movies_prices = {
    'Inception': 12,
    'Avatar': 15,
    'Moana': 8
}

movies_prices['Fleabag'] = 100

movies_prices['Inception'] = 10

for movie in movies_prices:
    print(movie)

for movie, price in movies_prices.items():
    print(f'{movie} - ${price}')


# %% Übung 2: Kino-Manager - Die Rückkehr 🎬
# Aufgabe:
# Erweitere nun dein Kino-Manager-Programm, indem du einige Funktionen
# hinzufügst, um es interaktiver und dynamischer zu gestalten.

# 1. Definiere eine Funktion `add_movie()`, die einen Filmtitel und den Preis
#    entgegennimmt und den Film zum `movies_prices` Dictionary hinzufügt. Wenn
#    der Film bereits existiert, sollte eine Nachricht ausgegeben werden, dass
#    der Film bereits vorhanden ist.

#     Beispiel-Eingabe: `"The Matrix", 10`

# 2. Definiere eine Funktion `update_price()`, die es dir ermöglicht, den Preis
#    eines bestehenden Films zu aktualisieren. Sie sollte den Filmtitel und den
#    neuen Preis als Argumente annehmen. Wenn der Film nicht existiert, sollte
#    eine Nachricht ausgegeben werden, dass der Film nicht gefunden wurde.
# 3. Definiere eine Funktion `get_ticket_price()`, die einen Filmtitel als
#    Eingabe entgegennimmt und den Preis des Films zurückgibt. Wenn der Film
#    nicht im Dictionary vorhanden ist, gibt sie `"Movie not found!"` zurück.
# 4. Definiere eine Funktion `remove_movie()`, die einen Film anhand des Titels
#    aus dem `movies_prices` Dictionary entfernt.

'''
movies_prices = {'Inception' : 12,
                 'Avatar' : 15,
                 'Moana' : 8}

def add_movie(title, price):
  movies_prices[title] = price

'''


# %% Übung 3: Notenrechner für Schüler 📊
# Aufgabe:
# Du baust einen Notenverfolger für Schüler. Die Namen der Schüler sind die
# Schlüssel und die Notenlisten die Werte.

# 1. Kopiere dieses Dictionary `student_grades`:

#     ```python
#     student_grades = {
#         "emma_schneider": [88, 92, 79],
#         "jonas_muller": [76, 81, 85],
#         "ben_fischer": [90, 87, 93],
#         "felix_wagner": [72, 75, 70],
#         "lena_hoffmann": [95, 89, 91]
#     }
#     ```

# 2. Berechne und drucke die beste Note für jeden Schüler. Die beste Note ist
#    die höchste Note in der Liste des jeweiligen Schülers.
# 3. Berechne und drucke die Durchschnittsnote für jeden Schüler über alle
#    Fächer hinweg, abgerundet auf die nächstniedrigere ganze Zahl, z. B. `86.7
#    → 86` (Hinweis: Verwende eingebaute List-Operationen)
# 4. Erstelle eine Funktion `find_top_student(student_grades)`, die:
#     1. Das Dictionary `student_grades` entgegennimmt.
#     2. Den Namen des Schülers mit der höchsten Durchschnittsnote zurückgibt.

student_grades = {
    "emma_schneider": [88, 92, 79],
    "jonas_muller": [76, 81, 85],
    "ben_fischer": [90, 87, 93],
    "felix_wagner": [72, 75, 70],
    "lena_hoffmann": [95, 89, 91]
}


# %% Live-Demo: Dictionaries (Telefonbuch)

telefonbuch = {
   "Meier":   324234,
   "Muller":  1111
}


einkauf = ["Apfel", "Birne"]


####### suchen
# dict[key] => value
telefonbuch["Schulze"]  # KeyError: "Schulze" gibt es noch nicht


######### hinzufügen, insert

# dict[key] = value

telefonbuch["Schulze"] = 12312312


# überschreiben, update
# key eindeutig unique
telefonbuch["Schulze"] = 0

##### delete / löschen
del telefonbuch["Schulze"]


# welche keywords sind erlaubt ?

#      string  häufig
#      alles was immutable unveränderbar

# values:
#  alles


#  iteration

# keys
for eintrag in telefonbuch:
    print(eintrag)

# keys
for eintrag in telefonbuch.keys():
    print(eintrag)

# values
for eintrag in telefonbuch.values():
   print(eintrag)


# (key, value) paare: tuples


for name, nummer in telefonbuch.items():
   print(name, "hat die Nummer", nummer)