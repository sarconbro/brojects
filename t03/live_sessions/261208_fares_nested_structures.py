"""Nested structures – live session 08.12.2026 (Term 3).

Instructor: Fares Ben Halima
Lists and dictionaries inside each other: matrix, dict of dicts, list of
dicts.
"""


# %% 1 – Matrix: Zugriff und Entpacken

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0][0])  # 1
print(matrix[1][1])  # 5

print(matrix[0])  # [1, 2, 3]
print(matrix[0][2])  # 3

print(matrix)
print(len(matrix))  # 3
print(len(matrix) * len(matrix))

for x, y, z in matrix:
    print(x, y, z)

try:
    # ValueError: jede Zeile ist eine Liste mit 3 Werten, nicht 2
    for x, y in matrix:
        print(x, y)
except Exception as e:
    print(e)


# %% 2 – Matrix mit unterschiedlich langen Zeilen

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9, 10, 11, 12],
    [13]
]
print('---len(matrix)---')
print(len(matrix))


print('---for liste in matrix / print liste---')
# Jedes Listenelement komplett in eigener Zeile
for liste in matrix:
    print(liste)


print('---for liste in matrix: / total += len(liste) / print total---')
# Alle Elemente in der Matrix zählen, auch wenn versch. lange Listen
total = 0

for liste in matrix:
    total += len(liste)

print(total)


print('---for liste in matrix: / for num in liste: / print(num, end=\' \')---')
# Alle Elemente der Reihe nach durch die Listen ausgeben, aber in einer Zeile
for liste in matrix:  # englisch: list
    for num in liste:
        print(num, end=' ')
print()

# Muster, zum Beispiel für JSON
print('---for reihe in matrix: / for num in reihe: / print(num, end=\' \')---')
for reihe in matrix:  # englisch: row
    for num in reihe:
        print(num, end=' ')
print()


# %% 3 – Nested Structures: Dict in Dict

students = {
    'Alice': {
        'age': '15',
        'grade': '85'
    },
    'Bob': {
        'age': '17',
        'grade': '90'
    }
}

print(students['Alice'])
print(students['Alice']['age'])
print(students['Bob']['grade'])


# %% 4 – Dicts in einer Liste

students_als_liste = [
    {
        'name': 'Alice',
        'age': '15',
        'grade': '85'
    },
    {
        'name': 'Bob',
        'age': '17',
        'grade': '90'
    }
]

print(students_als_liste[0])
print(students_als_liste[1]['age'])


# %% 5 – Übung: Durchschnittsnoten
# https://app.masterschool.com/campus/notion/1d79418319f380ab8ff6d150e840e068
# Aufgabe:
# Deine Aufgabe ist es, ein Python-Programm zu schreiben, das die folgenden
# Aufgaben ausführt:
# - Berechne den Durchschnitt der Noten für jeden Schüler.
# - Gib den Namen, das Alter, die Klassenstufe und den Durchschnitt der
#   Noten für jeden Schüler aus.
#
# Tipps:
# - Verwende Iteration und den Zugriff auf Werte aus verschachtelten
#   Datenstrukturen.
# - Zerlege das Problem in kleinere, handhabbare Schritte.
# - Lass die Klassenstufe zuletzt.

# List of dictionaries: Each dictionary represents additional information
# about a student.
student_info = [
    {"name": "Alice", "age": 18, "gender": "female"},
    {"name": "Bob", "age": 17, "gender": "male"},
    {"name": "Charlie", "age": 18, "gender": "male"}
]

# List of lists: Each inner list represents the grades of a student.
student_grades = [
    [85, 90, 88],
    [75, 80, 82],
    [92, 95, 89]
]

# Dictionary of dictionaries: Each inner dictionary represents additional
# information about a student.
student_details = {
    "Alice": {"city": "New York", "grade_level": "Senior"},
    "Bob": {"city": "Los Angeles", "grade_level": "Junior"},
    "Charlie": {"city": "Chicago", "grade_level": "Senior"}
}


def print_student_overview():
    for i in range(len(student_info)):
        name = student_info[i]['name']
        age = student_info[i]['age']
        grade_level = student_details[name]['grade_level']
        average_grade = sum(student_grades[i]) / len(student_grades[i])

        print(f'Student : {name}')
        print(f'Age: {age}')
        print(f'Average Grade:  {average_grade:.2f}')
        print(f'Grade Level: {grade_level}')
        print()


print_student_overview()


# %% 5 – Alternative: Musterlösung von Fares

for i in range(len(student_info)):
    name = student_info[i]["name"]
    age = student_info[i]["age"]

    grades = student_grades[i]
    average = sum(grades) / len(grades)

    grade_level = student_details[name]["grade_level"]

    print(f"Student: {name}")
    print(f"Age: {age}")
    print(f"Average Grade: {average:.2f}")
    print(f"Grade Level: {grade_level}")
    print()


# %% 5 – Bonus: Stadt des besten Schülers (Musterlösung von Fares)
# Aufgabe:
# Aus welcher Stadt kommt der Schüler mit dem höchsten Notendurchschnitt?
# Schreibe Code, der auch für neue Sets von Schülern funktioniert, nicht nur
# für dieses Set. Konzentriere dich zuerst darauf, ihren Namen zu finden.
#
# Nutzt die Daten aus Zelle 5 – die vorher ausführen.

best_average = 0
best_student = None

for i in range(len(student_info)):
    name = student_info[i]['name']
    grades = student_grades[i]

    average = sum(grades) / len(grades)

    if average > best_average:
        best_average = average
        best_student = name

city = student_details[best_student]['city']

print(f'Best Student: {best_student}')
print(f'Average Grade: {best_average:.2f}')
print(f'City: {city}')
