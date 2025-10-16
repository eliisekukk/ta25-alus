# yl3
# Kirjuta programm, mis küsib kasutajalt täisarvu n vahemikus 1-9. 
# Arvuta n + nn + nnn väärtus ja väljasta see. 
# (Näiteks kui kasutaja sisestab 2, siis on vaja väljastada tulemus 2 + 22 + 222 = 246). 
# Ära kasuta korrutamistehet. 
# Ülesanne on lahendatav ainult liitmise operaatorit kasuades.

import math
n = int(input('number between 1 to 9:'))
n1 = int('%s' % n) 
n2 = int('%s%s' % (n, n))
n3 = int('%s%s%s' % (n, n, n))
print(n1 + n2 + n3)