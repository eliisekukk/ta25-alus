# Kolmnurki liigitatakse külgede pikkuse järgi erikülgseteks, võrdhaarseteks ja võrdkülgseteks. 
# Kirjutada programm, mis küsib kasutajalt kolme külje pikkused ning väljastab vastusena kolmnurga liigi. 
# Lisaks tuleb kontrollida, kas etteantud küljepikkustega kolmnurk saab üldse eksisteerida. 
# Külje pikkused ei pea olema täisarvud. (ujukomaarv - float)

a = float(input("enter length of side a: "))
b = float(input("enter length of side b: "))
c = float(input("enter length of side c: "))

def checkValidity(a, b, c): 
    if (a + b <= c) or (a + c <= b) or (b + c <= a) :
        return False
    else:
        return True  

if checkValidity(a, b, c):
    print("Valid") 
else:
    print("Invalid")

if a == b == c :
    print("Equilateral triangle")
elif a == b or b == c or c == a:
    print("Isosceles triangle")    
else:
    print("Scalene triangle")



