#Kivi-paber-käärid mäng. 
#Arvuti mõtleb välja ühe variandi - kivi, paber või käärid. Arvuti küsib kasutaja valikut. Programm ütleb, kes võitis.
#Täienda programmi nii, et mängitakse seni, kuni kasutaja ei taha enam mängida.

import random
options = ['rock', 'paper', 'scissors'] #määrab listi, mis sisaldab kolme mänguvõimalust.
while True: #algab lõpmatu tsükkel, mis võimaldab mängida seni, kuni kasutaja otsustab mängust lahkuda.
    computer_choice = random.choice(options)
    user_choice = input("Choose rock, paper, or scissors (or 'quit' to exit): ").lower() #küsib kasutajalt valikut ja teisendab selle väikesteks tähtedeks, et tagada ühtlus võrreldes arvuti valikuga.
    
    if user_choice == 'quit':
        print("Thanks for playing!")
        break #kontrollib, kas kasutaja sisestus on 'quit'. Kui jah, siis väljastab tänusõnumi ja katkestab tsükli, lõpetades mängu.
    elif user_choice not in options:
        print("Invalid choice. Please try again.")
        continue
    
    print(f"Computer chose: {computer_choice}")
    
    if user_choice == computer_choice: #kontrollib, kas kasutaja valik on sama mis arvuti valik. Kui jah, siis mäng lõpeb viigiga.
        print("It's a tie!")
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'paper' and computer_choice == 'rock') or \
         (user_choice == 'scissors' and computer_choice == 'paper'):
        print("You win!")
    else:
        print("Computer wins!") 