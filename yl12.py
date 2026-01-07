# Anna muutuja väärtuseks list kolmest oma lemmik puuviljast ja väljasta see
# Väljasta listi esimene väärtus
# Lisa listi lõppu uus puuvili
# Väljasta listi viimane väärtus
# Muuda ühe elemendi väärtust ja väljasta kogu list
# Kontrolli kas väärtus (näiteks õun) eksisteerib listis
# Väljasta listi pikkus
# Eemalda listist element ja väljasta kogu list
# Muuda listi järjekord vastupidiseks
# Sorteeri list ja väljasta

fruits = ["watermelon", "orange", "pear"]

print(fruits[0])

fruits.append("apple")
print(fruits)

print(fruits[len(fruits)-1])
print(fruits[-1])

fruits[1] = "peach"
print(fruits)

if "apple" in fruits:
    print("Yes, apple is in the list")


print(len(fruits))

fruits.remove("peach")
print(fruits)

fruits.sort()
print(fruits)

fruits.reverse()
print(fruits)

print()
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[-1:-4:-1])