#Írj egy programot, amely tartalmaz egy 'osszegzo' nevű függvényt, ami a paraméterként átvett listaelemeket (egész számokat) 
#összeadja és az összegükkel tér vissza! A program tartalmazza a függvény hívását is!

def osszegzo(num):
    osszead = 0
    for i in num:
        osszead += i
    return osszead

num = [1, 2, 3, 4, 5, 6, 7, 8, 9]
sum = osszegzo(num)
print(sum)