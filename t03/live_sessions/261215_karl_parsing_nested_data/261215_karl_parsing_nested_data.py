"""Parsing nested data – live session 15.12.2026 (Term 3).

Instructor: Karl Miklautz
Turning data from files into nested Python structures like lists and
dictionaries: reading, parsing and filtering nested data.
"""


#%% 1 –
#
# path = 'grades.txt'
#
# with open(path, 'r') as file:
#     data = file.read()
#
# print(data, repr(data))
# print(data.split('\n\n'))
#
# data_sep = data.split('\n\n')
# print(data_sep)
# students = []
# for student in data_sep:
#     print(student)
#     print(repr(student))
#     splitted = student.split('\n')
#     student_name = splitted [0]
#     student_grades = splitted[1:]
#     student_dict = {'name': student_name, 'grade': student_grades}
#     students.append(student_dict)

#%%

path = 'user_info1.txt'

with open(path, 'r') as file:
    data = file.read()

data_sep = data.split('>')
print(repr(data_sep))

students = []

for student in data_sep:
    if not student:
        continue
    splitted = student.split('\n')
    student_id = splitted[0]
    name_key, name_value = splitted[1].split(': ')[0], splitted[1].split(': ')[1]
    age_key, age_value = splitted[2].split(': ')[0], splitted[2].split(': ')[1]
    food_key, food_value = splitted[3:][0], splitted[3:][1:3]
    print(repr(food_key))
    student_dict = {student_id : { name_key : name_value, age_key : age_value, food_key : food_value}}
    students.append(student_dict)
#
# print(student_dict)
# print(students)

#%%

with open("user_info1.txt", "r") as file:
    data = file.read()

students = {}

for line in data.split("\n"):
    if line.startswith(">"):
        current_id = line[1:].strip()
        students[current_id] = {}
    elif line.startswith("name"):
        current_name = line.split(":")[1].strip()
        students[current_id]["name"] = current_name
    elif line.startswith("age"):
        current_age = line.split(":")[1].strip()
        students[current_id]["age"] = current_age
    elif line == "favorite_food:":
        students[current_id]["favorite_food"] = []
    else:
        students[current_id]["favorite_food"].append(line)

print(students)