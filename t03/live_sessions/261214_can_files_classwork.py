"""Classwork – Files: Pulp Fiction (live session 14.12.2026, Can).

Source: https://app.masterschool.com/campus/notion/1d89418319f380a9a88fc7c62388bf82
Benötigte Dateien (Download über die Links auf der Seite):
pulp_fiction.txt, imdb_top_1000.csv – im selben Ordner wie diese Datei ablegen.
"""

#%% Übung 1 – Namen tauschen
# Aufgabe:
# Tausche Vincent und Jules im Skript. Jeder „Vincent“ soll zu „Jules“ werden
# und jeder „Jules“ zu „Vincent“. Speichere das geänderte Skript als
# vince_and_jules.txt.

jules = 'Jules'
vincent = 'Vincent'

with open('pulp_fiction.txt', "r") as pulp_fiction:
    for line in pulp_fiction.readlines():
        for jules in line:
            pulp_fiction.write(vincent)


#!/usr/bin/env python3 - Karstens Lösung

FILE_IN = "pulp_fiction.txt"
FILE_OUT = "vince_and_jules.txt"


def exercise1():
    # Open a FILE_IN
    replaceds = []
    with open(FILE_IN, "r") as royale:
        for line in royale:
            replaced = replace_in_line(line)
            replaceds.append(replaced)
    write_to_file(replaceds, FILE_OUT)


def replace_in_line(line: str) -> str:
    temp1 = line.replace("VINCENT", "XXXREPLACINGXXX")
    temp2 = temp1.replace("JULES", "VINCENT")
    replaced = temp2.replace("XXXREPLACINGXXX", "JULES")
    return replaced


def write_to_file(lines: list, filename: str):
    create_empty_file(filename)
    with open(filename, "a", encoding="utf-8") as file:
        file.write("".join(lines))


def create_empty_file(filename: str) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.write("")


if __name__ == "__main__":
    exercise1()

#%% Übung 2 – Wolfs Weisheit
# Aufgabe:
# Winston Wolfe ist der Problemlöser schlechthin. Extrahiere alle Zeilen des
# Wolfes in eine neue Datei namens the_wolf.txt.

BASE_DIR = 't03/live_sessions/'

wolf = 'THE WOLF'

with open(f'{BASE_DIR}the_wolf.txt', 'w') as the_wolf:
    with open(f'{BASE_DIR}pulp_fiction.txt', 'r') as pulp_fiction:
        collecting = False
        for line in pulp_fiction.readlines():
            if line.strip() == wolf:
                collecting = True
            elif not line.strip():
                collecting = False
            elif collecting:
                the_wolf.write(line)



#%% Übung 3 – Ein gutes Kinojahr
# Aufgabe:
# Analysiere die CSV mit den Top-Filmen auf IMDB und erstelle eine neue CSV
# nur mit Filmen, die 1994 erschienen sind.

