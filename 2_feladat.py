"""
Írj egy programot, amely tartalmaz egy 'paros_e' nevű függvényt, amely True értékkel tér vissza,
ha a paraméterként átvett listaelemek (egész számok) között van páros, ellenkező esetben a visszatérési érték False!
A program tartalmazza a függvény hívását is!
"""

def paros_e(list):
    for i in list:
        if i % 2 == 0:
            return True
    return False
    
list = [1, 3, 5, 6, 7, 9]
paros_e = paros_e(list)
print(paros_e)