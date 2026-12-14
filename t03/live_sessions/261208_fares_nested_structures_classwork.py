"""Classwork – Nested structures (live session 08.12.2026, Fares).

Source: https://app.masterschool.com/campus/notion/1d79418319f380ab8ff6d150e840e068
"""


#%% Daten

# List of dictionaries: Each dictionary represents additional information about a student.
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

# Dictionary of dictionaries: Each inner dictionary represents additional information about a student.
student_details = {
    "Alice": {"city": "New York", "grade_level": "Senior"},
    "Bob": {"city": "Los Angeles", "grade_level": "Junior"},
    "Charlie": {"city": "Chicago", "grade_level": "Senior"}
}


#%% Aufgabe – Durchschnitt und Ausgabe
# Aufgabe:
# Berechne den Notendurchschnitt für jeden Schüler. Gib Name, Alter,
# Klassenstufe und Durchschnitt für jeden Schüler aus. Tipps: Iteration und
# Zugriff auf verschachtelte Strukturen; in kleine Schritte zerlegen; die
# Klassenstufe zuletzt.
# Beispielausgabe:
# Student: Alice
# Age: 18
# Average Grade: 87.67
# Grade Level: Senior
# -
# Student: Bob
# Age: 17
# Average Grade: 79.00
# Grade Level: Junior
# -
# Student: Charlie
# Age: 18
# Average Grade: 92.00
# Grade Level: Senior


#%% Bonus – Stadt des besten Schülers
# Aufgabe:
# Aus welcher Stadt kommt der Schüler mit dem höchsten Notendurchschnitt?
# Schreibe Code, der auch für neue Sets von Schülern funktioniert. Finde zuerst
# den Namen.
