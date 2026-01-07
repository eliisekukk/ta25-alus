# Küsi kasutajalt lemmikloom. Väljasta selle muutuja esimene täht.
# Koosta list, mis koosneb kolmest loomast.
# Lisa selle listi lõppu kasutaja sisestatud lemmikloom.
# Väljasta see lemmikloomade list.
# Väljasta listi viimase elemendi viimane täht.

pet = input("Enter pet: ")
print(pet[0][0])

animals = ["cat", "dog", "bird"]

animals.append(pet)
print(animals)
print(animals[-1][-1])

