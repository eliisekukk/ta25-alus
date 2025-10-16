# yl6
# Kirjuta programm, mis leiab kolmest kasutaja poolt sisestatud arvust maksimumi (ära kasuta max funktsiooni). (loogikatehted - logic operators)

a = float(input('input a number: '))
b = float(input('input another number: '))
c = float(input('and another one: '))

if ( a >=  b ) and ( a >= c):
   largest = a
elif ( b >=  a ) and (b >= c):
   largest = b
else:
   largest = c

print("The largest number is", largest)


