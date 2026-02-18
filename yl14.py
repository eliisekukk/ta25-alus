# Kirjuta programm, mis küsib kasutajalt failinime kujul “failinimi.ext” (ext - extension - faili laiend) ja prindib välja laiendi (“ext”).
# (str.split)

filename = input("Please enter a filename with extension: ")
extension = filename.split(".")[-1]
print(f"The extension is:{extension}")