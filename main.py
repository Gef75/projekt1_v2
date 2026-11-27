# první projekt - analyzátot textu - Daniel Kroupa

oddelovac = 40 * "."

TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
    ]

users = {
        'bob': '123',
        'ann': 'pass123',
        'mike': 'password123',
        'liz': 'pass123',
        'a':'a'
        }

ESCAPE_CODE = ['q','Q','x','X']

# logování uživatele
print(oddelovac)
user = input('User name : ')
psw = input('Password : ')

if not user or not psw:
    print('Invalid input !!!')
    exit()

# Kontrola uživatele
if user in users and users[user] == psw:
    print('Welcome to the app,', user, '. We have 3 texts to be analyzed.')    
else:
    print('Invalid login')
    exit()
        
print(oddelovac)

# výběr textu
for row in range(len(TEXTS)):
    print('\nText', row + 1, ': ', TEXTS[row], sep='')

while True:
    volba = input("Choose a text number (1 to 3) to be analyzed :")
    if volba in ESCAPE_CODE:
        print('Konec')        
        exit()
    if volba.isnumeric() and int(volba) >= 1 and int(volba) <= 3:
        print(oddelovac)  
        print('You have chosen option :',int(volba))
        selected_text = TEXTS[int(volba)-1]
        break
    if volba.isnumeric() and volba not in ['1','2', '3']:
        print(oddelovac)  
        print('The selection does not correspond to the required range.')
        exit()
    if not volba.isnumeric():
        print('A choice is not a number !!!')
        
print(oddelovac)                
       
# analýza textu 
analysis = {
    'words_number' : 0, 
    'words_title': 0, 
    'words_upper': 0, 
    'words_lower': 0, 
    'words_numeric': 0, 
    'numeric_sum': 0 
    }

frequency = list()

for pocet in selected_text.split():
    pocet = pocet.replace(",","").replace(".","")         
    if pocet.strip():
        analysis['words_number'] += 1
        frequency.append(len(pocet))
        if pocet.istitle():
            analysis['words_title'] += 1
        if pocet.isupper():
            analysis['words_upper'] += 1    
        if pocet.islower():
            analysis['words_lower'] += 1    
        if pocet.isnumeric():
            analysis['words_numeric'] += 1
            analysis['numeric_sum'] += int(pocet)      
print(":", pocet)
# zpracování výstupu
print('There are', analysis['words_number'], 'words in the selected text.', sep=" ")
print('There are', analysis['words_title'], 'titlecase words.', sep=" ")
print('There are', analysis['words_upper'], 'uppercase words.', sep=" ")
print('There are', analysis['words_lower'], 'lowercase words.', sep=" ")
print('There are', analysis['words_numeric'], 'numeric strings.', sep=" ")
print('The sum of all the numbers ', analysis['numeric_sum'], '.', sep="")

counter = list()

# tabulka zpracování hlacičky
header = ["|", "LENGTH", "|", "CHART", "|", "NUMBER", "|"]
width_header_length = len(header[1]) + 2  # +2 kvůli stringu "| " na začátku
width_header_chart = len(header[3])
width_header_number = len(header[5])

# tabulka zpracování přehledu/histogramu
for element in set(frequency):   
    counter.append((element, frequency.count(element)))         
counter.sort(key=lambda x: x[0])  # seřazení výsledků

width_column_length = max(polozka[0] for polozka in counter)  # nejdelší slovo
width_column_chart = max(polozka[1] for polozka in counter)   # njčastější výskyt
separator_column_length, separator_column_chart  = 0, width_column_chart - width_header_chart 
print(separator_column_chart)
separator_header = width_header_length + width_header_chart + width_header_number + 10 + separator_column_chart

print("-" * separator_header)
print(f'''{header[0]} {header[1]}{""} {header[2]} {header[3]} {" " * separator_column_chart}{header[4]} {header[5]} {""} {header[6]}''')

print("-" * separator_header)

# tabulka výsledky
for length, number in counter: 
    separator_column_length = width_header_length - len(str(length))
    separator_column_chart = (width_column_chart - number)  
    print(f'{" " * separator_column_length}{length} | {"*" * number}{" " * separator_column_chart} | {number}')    
    
print(oddelovac)


