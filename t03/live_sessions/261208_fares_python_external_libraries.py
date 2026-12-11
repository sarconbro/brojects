"""Python external libraries – live session 08.12.2026 (Term 3).

Instructor: Fares Ben Halima
Libraries: rich, matplotlib, dadjokes, faker, essential_generators, pytube.
Install with: uv pip install <name>
"""


#%% Intro – random: nächstes Reiseziel

import random

destinations = ['Dolomiten', 'China', 'Iran', 'Shenyang']

winner = random.choice(destinations)
print(f'Das nächste Ziel ist: {winner}')


#%% Intro – rich: farbige Ausgabe

import random

from rich.console import Console

destinations = ['Dolomiten', 'China', 'Iran', 'Shenyang']
# In PyCharm erkennt rich das Terminal oft nicht und lässt die Farben weg;
# dann hilft Console(force_terminal=True).
console = Console()

winner = random.choice(destinations)
console.print(f'Das nächste Ziel ist: [bold green]{winner}[/bold green]')


#%% Intro – matplotlib: Balkendiagramm

import matplotlib.pyplot as plt

destinations = ['Dolomiten', 'China', 'Iran', 'Shenyang']
note = [400, 350, 300, 450]

plt.bar(destinations, note)
plt.title('destinations note')
plt.xlabel('destinations')
plt.ylabel('note')
plt.show()


#%% 1 – Dadjokes
# Aufgabe:
# Gehe auf PyPi.org und suche das Python-Modul „dadjokes“. Informiere dich,
# wie du das Modul installieren kannst, und installiere es in deinem
# Replit-Repository.
# Lies die Dokumentation weiter und suche den Code, mit dem du einen
# Papa-Witz abrufen und ausgeben kannst.
# Beispiel:
# I gave all my dead batteries away today, free of charge.

from dadjokes import Dadjoke

dadjoke = Dadjoke()
print(dadjoke.joke)


#%% 2 – Faker
# Aufgabe:
# Gehe auf PyPi.org und suche das Python-Modul „faker“. Informiere dich, wie
# das Modul installiert wird, und installiere es in deinem
# Replit-Repository.
# Lies die Dokumentation weiter und suche den Code, mit dem du einen falschen
# Namen, eine falsche Adresse usw. erstellen kannst.
# Beispiel:
# Tyler Larsen
# PSC 6351, Box 8414
# APO AA 94898

from faker import Faker

fake = Faker()

print(fake.name())
# 'Lucy Cechtelar'

print(fake.address())
# '426 Jordy Lodge
#  Cartwrightshire, SC 88120-6700'


#%% 3 – Dadjokes und Faker kombinieren
# Aufgabe:
# Versuche, Code aus beiden Bibliotheken zu verwenden, um einige
# interessante Ausgabebefehle zu erstellen.
# Beispiel:
# Tyler Larsen wohnt bei PSC 6351, Postfach 8414, APO AA 94898. Tylers
# Lieblingswitz lautet: „Ich habe heute alle meine leeren Batterien
# verschenkt – kostenlos.“

from dadjokes import Dadjoke
from faker import Faker

fake = Faker('de_DE')
dadjoke = Dadjoke()

name = fake.name()
adresse = fake.address()
joke = dadjoke.joke

print(f'{name} wohnt in {adresse}. ')
print(f'{name}s Lieblingswitz ist: "{joke}")')
print(f'Damit hat {name} nicht wirklich Geschmack bewiesen.')


#%% 3 – Alternative: Musterlösung von Fares

from dadjokes import Dadjoke
from faker import Faker

print("1. Dadjokes")

dad_joke = Dadjoke()
joke = dad_joke.joke
print(joke)

print("\n2. Faker")

fake = Faker("de_DE")
name = fake.name()
address = fake.address()

print(name)
print(address)

print("\n3. Dadjokes und Faker kombinieren")

# Die Adresse für den Satz in eine Zeile bringen
address_one_line = address.replace("\n", ", ")

print(f"{name} wohnt hier: {address_one_line}.")
print(f"Der Lieblingswitz von {name} lautet: „{joke}“")


#%% 4 – Extra: essential_generators
# Aufgabe:
# Versuche doch einmal, einige der anderen Bibliotheken zu nutzen, über die
# wir heute gesprochen haben: essential_generators, pytube, matplotlib,
# pillow.

from essential_generators import DocumentGenerator

gen = DocumentGenerator()

print(gen.email())


#%% 4 – Extra: pytube (Beispiel aus der Dokumentation)

from pytube import YouTube

YouTube('https://youtu.be/2lAe1cqCOXo').streams.first().download()
yt = YouTube('http://youtube.com/watch?v=2lAe1cqCOXo')
(yt.streams
    .filter(progressive=True, file_extension='mp4')
    .order_by('resolution')
    .desc()
    .first()
    .download())
