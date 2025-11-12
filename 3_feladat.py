"""
Írj egy programot, amely tartalmaz egy 'harommal_oszthatok' nevű függvényt, amely a paraméterként átvett listában megvizsgálja,
hogy hány darab hárommal osztható szám van, és ezzel az értékkel tér vissza! 
A program tartalmazza a függvény hívását is!
"""

def harommal_oszthatok(list):
    idk = 0
    for i in list:
        if i % 3 == 0:
            idk += 1
    return(idk)
list = [1, 3, 6, 9, 12]          
harommal_oszthatok = harommal_oszthatok(list)
print(harommal_oszthatok)