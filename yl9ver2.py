#Kolmnurki liigitatakse külgede pikkuse järgi erikülgseteks, võrdhaarseteks ja võrdkülgseteks. 
# Kirjutada programm, mis küsib kasutajalt kolme külje pikkused ning väljastab vastusena kolmnurga liigi. 
# Lisaks tuleb kontrollida, kas etteantud küljepikkustega kolmnurk saab üldse eksisteerida. 
# Külje pikkused ei pea olema täisarvud. (ujukomaarv - float)

a = float(input("input length of side a: "))
b = float(input("input length of side b: "))
c = float(input("input length of side c: "))

if a + b < c and a + c < b and b + c < a:
    print("Triangle is invalid")
    quit()

if a == b and b == c:
    print("Equilateral triangle")
elif a != b and b !=c and a !=c:
    print("Scalene triangle")
else:
    print("Isosceles triangle")