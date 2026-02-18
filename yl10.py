# Kirjuta programm, mis küsib kasutajalt nime, tervitab teda nimepidi, 
# küsib kasutajalt elukoha, kui elukoht on Saaremaa, siis väljastab mingi kommentaari, 
# küsib kasutajalt vanuse, kui vanus on väiksem kui 18, siis ütleb, et kasutaja on liiga noor, et autot juhtida, 
# kui vanus on 18, siis õnnitleb täisealiseks saamise puhul, 
# kui kasutaja on vanem kui 18, siis ütleb, et kasutaja võib autot juhtida. (sõne - string)

name = input("enter your name: ")
print(f"Hello, {name}!")

residence = input("Where do you live? ")
if residence == "Saaremaa":
    print("Saaremaa is a beautiful place!")

age = int(input("How old are you? "))
if age < 18:
    print("You are too young to drive a car.")
elif age == 18:
    print("Congratulations on becoming an adult!")
else:
    print("You are old enough to drive a car.")