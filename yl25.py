#Koosta dictionary vähemalt viie endale iseloomuliku tunnusega (näiteks: eesnimi, perenimi, sünniaasta, elukoht, lemmik magustoit).
#Väljasta elukoht kahel erineval viisil (kasutades get() meetodit ja mitte kasutades seda).
#Muuda magustoidu väärtust.
#Tee kordus üle dictionary ja väljasta kõik võtmed.
#Tee kordus üle dictionary ja väljasta kõik väärtused (pööra tähelepanu sellele, et saab mitmel viisil, proovi erinevaid võimalusi).
#Kontrolli, kas isikukood on dictionary's olemas.
#Leia dictionary suurus (elementide arv).
#Lisa element enda pikkuse jaoks.
#Eemalda element sünniaasta (pane tähele, et saab mitut moodi).
#Pane tähele, et del võtmesõnaga on võimalik kogu dictionary kustutada.
#Saa aru ja katseta del võtmesõna ja clear meetodi erinevusest.
#Tutvu kõigi dictionary meetoditega.

person = {
    'first_name': 'Kirsi',
    'last_name': 'Kivi',
    'birth_year': 1990,
    'city': 'Viljandi',
    'favorite_dessert': 'chocolate'
}
print(person['city']) #väljasta elukoht kasutades võtme süntaksit
print(person.get('city')) #väljasta elukoht kasutades get() meetodit
person['favorite_dessert'] = 'ice cream' #muuda magustoidu väärtust
print(person['favorite_dessert'])
print(person.keys()) #väljasta kõik võtmed
print(person.values()) #väljasta kõik väärtused
print('personal_code' in person) #kontrolli, kas isikukood on dictionary's olemas
print(len(person)) #leiab dictionary suuruse (elementide arv)
person['height'] = 160 #lisa element enda pikkuse jaoks
print(person)
del person['birth_year'] #eemalda element sünniaasta
print(person)
person.clear() #kustutab kõik dictionary elemendid, jättes tühjaks
print(person)
