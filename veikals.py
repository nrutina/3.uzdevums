cenradis = {"Bruņas": 100,"Katana": 150,"Vairogs": 80,"Loks": 120,"Bulta": 5,}

def pirkt_lietu(nosaukums):
    if nosaukums in cenradis:
        return cenradis [nosaukums]
    else:
        return 0


nosaukums = input("Ievadi priekšmeta nosaukumu: ")
cena = pirkt_lietu(nosaukums)

if cena > 0:
    print(f"Priekšmeta '{nosaukums}' cena ir {cena}")
else:
    print("Šāds priekšmets nav pieejams.")


