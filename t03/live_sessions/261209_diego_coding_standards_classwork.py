"""Classwork – Coding standards (live session 09.12.2026, Diego).

Source: https://app.masterschool.com/campus/notion/1d69418319f380b89c29e98ac8a0af90
"""


#%% Richtlinien
# Aufgabe:
# Verbessere die Codeausschnitte mit allem, was wir über Codierungsstandards
# gelernt haben. Achte auf: aussagekräftige Namen, fehlende Docstrings, falsche
# Einrückung, kein / zu viel Abstand, nicht „pythonic“, überflüssige / fehlende
# Kommentare, Funktionen mit mehr als einer Aufgabe. Hilfen: Coding-Standards-
# Cheatsheet, PEP 8, Clean Code in Python, The Zen of Python (import this).


#%% Codeausschnitt 1

def categorizeAge(AGE):
    if AGE<13:
        return "Child"
    else:
        if AGE<20:
            return "Teen"
        else:
            if AGE<60:
                return "Adult"
            else:
                return "Senior"


#%% Codeausschnitt 2

# Startcode (als Kommentar, weil er absichtlich nicht lauffähig ist):
# def Func1(Data):
#  tmp = []
#  for x in Data:
#    if x%2==0:
#    tmp.append(x)
#  return tmp


#%% Codeausschnitt 3

def processdata(data):
    # Create empty list
    result = [   ]
    # Loop through data
    for item in data:
        # Multiply by 2
        x = item * 2
        # Append to list
        result.append(x)
    # Return result
    return result


#%% Codeausschnitt 4

def fnd_mx(lst):
    max_val = lst[0]
    for i in range(1, len(lst)):
      if lst[i] > max_val:
        max_val = lst[i]
    return max_val


#%% Codeausschnitt 5

# Startcode (als Kommentar, weil er absichtlich nicht lauffähig ist):
# def print_now_and_get_minutes_in_year(years):
#         print(now.time())
#     return years * 60 * 24 * 365


#%% Codeausschnitt 6

def lol(numbers):
    out = []
    for l in numbers:
        if l>= 2:
            #good flag
            notgood = False
            #chaeck if prime
            for i in range(2,l):
                if l % i == 0:
                    notgood=True; break
            if not notgood:
                out.append(l)
    return out


#%% Codeausschnitt 7

def A(p,n=10):
    """
    Analyze word frequency in a text file.
    Args:
        p (str): Path to the text file
        n (int): Number of top frequent words to return
    
    Returns:
        list: Top N most frequent words with their counts
    """
    z={}
    try:
        f=open(p,'r')
        t=f.read().lower()
        f.close()
        w=t.split()
        for x in w:
            x=x.strip('.,!?():;[]"\'')
            if x!='':
                if x in z:z[x]+=1
                else:z[x]=1
        
        y=list(z.items())
        for m in range(len(y)):
            for k in range(0, len(y)-m-1):
                if y[k][1] < y[k+1][1]:
                    y[k], y[k+1] = y[k+1], y[k]
        return y[:n]
    except:
        return "err"
