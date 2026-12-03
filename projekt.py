class Auto:
    def __init__(self, spz, znacka, spotreba, kapacita):

        self.spz = spz
        self.znacka = znacka
        self.spotreba = spotreba
        self.kapacita = kapacita
        self.palivo = 0
        self.najeto = 0

    def natankuj(self, litry):
       if litry > self.kapacita - self.palivo:
           raise ValueError("nelze natankovat")
       self.palivo += litry

    def dojezd(self):
        return 100 * self.palivo / self.spotreba

    def jed(self, km):
        if km > self.dojezd():
            raise ValueError("Nelze ujet na zbyvajici palivo")
        self.najeto += km
        self.palivo -= km * self.spotreba / 100

    def __str__(self):
        return f"{self.znacka} {self.spz}: {self.spotreba} km/100, {self.palivo}/{self.kapacita} 1, {self.kapacita} 1, {self.najeto} km"

class Garaz:
    def __init__(self, nazev):
        self.nazev = nazev
        self.auta = []

    def pridej_auto(self, auto):
        self.auta.append(auto)

    def najdi_auto(self, spz):
        for auto in self.auta:
            if auto.spz == spz:
                return auto
        return None

    def celkem_najeto(self):
        return sum(auto.najeto for auto in self.auta)

    def potrebuji_natankovat(self):
        return [auto for auto in self.auta if auto.palivo == 0]

if __name__ == "__main__":
    a = Auto("1ce1234", "Ford Transit", 8, 90)
    print(a)
    a.natankuj(90)
    print(a)
    a.jed(1000)
    print(a)
    
