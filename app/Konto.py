class Konto:
    def __init__(self, imie, nazwisko, pesel, kod_rabatowy = None):
        self.imie = imie
        self.nazwisko = nazwisko
        #PESEL
        if len(pesel) != 11:
            self.pesel = "Niepoprawny pesel!"
        else:
            self.pesel = pesel
        ##################################
        #KOD_RABATOWY
        if kod_rabatowy is None:
            self.saldo = 0
        elif kod_rabatowy[:5] != "PROM_":
            self.saldo = 0
        else:
            if len(kod_rabatowy[5:]) == 3:
                self.saldo = 50
            else:
                self.saldo = 0
        ##################################