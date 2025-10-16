# """ yl1
# Kirjuta programm, mis teisendab kasutaja poolt kroonides sisestatud summa eurodesse ja väljastab ümardatud tulemuse. (round) """

# """ kysime kasutajalt summa kroonides
# teisendame eurodesse eek / 15.6466
# valjastame tulemuse """



eek = input('EEK: ')
eur = int(eek) / 15.6466
print(round(eur, 2), eur)
