# yl7
# Kirjuta programm, mis ütleb, kas kasutaja poolt etteantud täisarv on paarisarv või mitte. (paarisarvu mõiste - odd/even)

 
n = int(input('insert a number: '))
mod = n % 2

if mod > 0 :
    print('this is an odd number')
else :
    print('this is an even number')