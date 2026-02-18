#Arvu arvamise mäng. 
#Arvuti mõtleb välja arvu nullist sajani. 
#Lase kasutajal pakkuda, mis arvu arvuti välja mõtles. 
# Vale pakkumise korral annab arvuti vihje, kas pakkumine on õigest arvust suurem või väiksem. 
# Pakkuda saab seni, kuni kasutaja on õige arvu pakkunud. 
# (juhuarv - random)

import random #toob suvlise arvu arvu genereerimiseks vajalikku mooduli
number = random.randint(0, 100) #arvuti mõtleb juhuarvu vahemikus 0 kuni 100, mille kasutaja peab ära arvama ja paneb selle muutujasse number
guess = None #määrab muutuja guess väärtuseks None, et see oleks alguses tühi ja saaks hiljem kontrollida, kas kasutaja on pakkumise teinud.
while guess != number: #ütleb, et seni, kuni kasutaja pakkumine (guess) ei ole võrdne arvuti mõeldud arvuga (number), jätkub mäng
    guess = int(input("Guess the number (between 0 and 100): "))
    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the number!")
