class Kurssi:
    def __init__(self, nimi: str, opintopisteet: int, arvosana: int = 0):
        self.nimi = nimi
        self.opintopisteet = opintopisteet
        self.arvosana = arvosana  # 0 = ei vielä suoritettu

    def __repr__(self):
        return f"{self.nimi} ({self.opintopisteet} op, {self.arvosana})"

def suoritetut(kurssit: list):
    return [kurssi for kurssi in kurssit if kurssi.arvosana > 0]

class opintorekisteri:
    def __init__(self, lista:list):
        self.kurssit = lista
        self.indeksi = 0

    def __iter__(self):
        return self
    def __next__(self):
        while self.indeksi < len(self.kurssit) and self.indeksi < 2:
            kurssi = self.kurssit[self.indeksi]
            self.indeksi += 1
            return kurssi
    

        raise StopIteration
def haetiedot():
    lista = []
    with open ("kurssit.csv") as tiedosto:
        sisalto = tiedosto.read()
        jaettu = sisalto.replace("\n", ",").split(",")
        i = 0
        while i < len(jaettu):
            lista.append(Kurssi(jaettu[i], jaettu[i+1], jaettu[i+2]))
            i += 3
    return lista

def lisaa_tiedostoon(kurssi:Kurssi):
    with open ("kurssit.csv", "a") as tiedosto:
        tiedosto.write(f"\n{kurssi.nimi},{kurssi.opintopisteet},{kurssi.arvosana}")


if __name__ == "__main__":
    #yhtfil = Kurssi("yhtfil", 5, 3)
    #lisaa_tiedostoon(yhtfil)
    kurssit = haetiedot()
    rek1 = opintorekisteri(kurssit)

    for kurssi in rek1:
        print(kurssi)



    
