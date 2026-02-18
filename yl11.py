# Kirjuta programm, mis küsib kasutajalt sisendina stringi.
# Eemalda selle sisendi algusest ja lõpust tühikud.
# String peab vastama tingimustele, et selles on vähemalt seitse sümbolit ja et sümbolite arv on paarituarvuline.
# Väljasta selle stringi kolm keskmist sümbolit.
# (stringi meetodid, list)


text = input("Enter a word: ")

text = text.strip()

print(text)

if len(text) <7 or len(text) % 2 == 0:
    print("text must be longer than 7 characters and an odd number")
else:
    middle_index = len(text) // 2
    middle_chars = text[middle_index - 1: middle_index + 2]
    print("The three middle characters are:", middle_chars)    
    