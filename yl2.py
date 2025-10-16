# yl2
# Kirjuta programm, mis küsib kasutajalt raadiuse ja arvutab ringi pindala ja ümbermõõdu. (math.pi)

# küsime raadiuse 
# arvutab pindala
# arvutab ümbermõõdu 
from math import pi
r = float(input('radius: '))
area = pi * r ** 2
print('if the radius is ' + str(r) + ' ,then the area is: ' + str(area))

print('input the radius: ')
r = float(input())
pi = 3.14
c = 2 * pi * r
print('the circumfrence of the circle is : ' + str(c))