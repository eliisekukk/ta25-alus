#Leia muutuja abil etteantud tekstis olevate täishäälikute (a, e, i, o, u, õ, ä, ö, ü) arv.

vowels = ['a','e','i','o','u','õ','ä','ü','ö']
text = 'Ametikool'

c = 0
for ch in text.lower():
    if ch in vowels:
        c += 1
        
print(c)