# 1️⃣ Finde heraus, wann ein Benutzer eine gerade Zahl eingibt
# Schreibe ein Programm, das den Benutzer wiederholt auffordert, eine Zahl einzugeben. Beende das Programm, wenn der Benutzer eine gerade Zahl eingibt.

number = -1
while number % 2 != 0:
    number = int(input('Please enter a number to find out if it is even: '))

# while True:
#   user_input = int(input("Enter a number: "))
#   if user_input % 2 == 0:
#     break
#   else: 
#     print("Work on that rookie numbers!")




# 2️⃣ Vier ungerade Zahlen
# Schreibe ein Programm, das den Benutzer wiederholt auffordert, Zahlen einzugeben. Beende das Programm, wenn der Benutzer genau 4 ungerade Zahlen eingegeben hat.


# number = int(input('Please enter a number to find out if it is even: '))
# while True:
#     if number % 2 == 0:
#         break

#     int(input('Please enter a number to find out if it is even: '))

#2
counter = 0
while counter < 4:
  user_input = int(input("Enter a number: "))
  if user_input % 2 == 0:
    counter += 1
  else: 
    print("haha hehe, not even (close)!")


# 3️⃣ Restaurantmenü-Bestellung
# Ein Restaurantmenü enthält nur 3 Artikel: Fisch, Pommes und Brot.
# Schreibe ein Programm, das den Benutzer wiederholt auffordert, eine Bestellung aufzugeben. Beende das Programm und gib eine Nachricht aus, die sagt „Bestellung erfolgreich aufgegeben“, sobald der Benutzer einen der 3 Artikel auf dem Menü eingibt.

#3 
menu = ["Fisch", "Pommes", "Brot"]
order = ""
while not order in menu:
  order = input("Wat willse? ")
  if order in menu:
    print("Bestellung erfolgreich aufgegeben")






# BONUS: Benutzername umwandeln
# Schreibe ein Programm, das den Benutzer wiederholt nach seiner E-Mail-Adresse fragt. Beende das Programm, wenn die E-Mail-Adresse gültig ist. Ein Beispiel für eine gültige E-Mail-Adresse ist user123@mail.com oder user123@mail.net.
# Der E-Mail-Präfix muss mindestens 5 Zeichen lang sein, z. B. user123.
# Muss das @Symbol enthalten.
# Die Domain muss z. B. mail.net oder mail.com sein

# while True:
#     number = int(input("Give in a number"))
#     if number % 2 == 0:
#         print('Number is gerade')
#         break
    

# odd_counter = 0

# while odd_counter < 4:
#     number = int(input('Give in a number: '))
#     if number % 2 != 0:
#         odd_counter += 1

# print('You gave in four odd numbers')


# menue = ['Fisch', 'Pommes', 'Brot']
# while True:
#     order = input('Give in ur order pls')
    
#     if order in menue:
#         print('oder sucess')
#         break
#     else:
#         print('not part of the menue')

# while True:
#     email = input('Type in Email pls!')
#     if '@' in email and '.' in email.split('@')[-1]:
#         username = email.split('@')[0]
#         print(f'Email correct ur username is: {username}')
#         break
#     else:
#         print('Email not correct, try again')