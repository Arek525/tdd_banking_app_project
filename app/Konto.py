class Konto:
    saldo = 0 #klasa KontoOsobiste i tak przypisze do salda wartość zgodną z kodem rabatowym
    historia = []
    #PRZELEWY
    def przelew_przychodzacy(self, kwota):
        self.saldo += kwota
        self.historia.append(kwota)

    def przelew_wychodzacy(self, kwota):
        if self.saldo < kwota:
            print(f"Nie można zrealizować przelewu, brakuje {kwota - self.saldo}zł")
        else:
            self.saldo -= kwota
            self.historia.append(-kwota)

    def przelew_wychodzacy_ekspresowy(self, kwota):
        if isinstance(self, KontoOsobiste):
            fee = 1
        else:
            fee = 5

        if self.saldo < kwota:
            print(f"Nie można zrealizować przelewu, brakuje {kwota - self.saldo}zł")
        else:
            self.saldo = self.saldo - kwota - fee
            self.historia.append(-kwota)
            self.historia.append(-fee)
    ##################################


class KontoOsobiste(Konto):
    def __init__(self, imie, nazwisko, pesel, kod_rabatowy = None):
        #IMIE I NAZWISKO
        self.imie = imie.capitalize()
        self.nazwisko = nazwisko.capitalize()
        ##################################

        #PESEL
        if len(pesel) != 11:
            self.pesel = "Niepoprawny pesel!"
        else:
            self.pesel = pesel
        ##################################

        #KOD_RABATOWY(wykluczamy seniorów <= 1960r.)
        if kod_rabatowy is None:
            self.saldo = 0
        elif kod_rabatowy[:5] != "PROM_" or int(pesel[2:4]) >= 81 or (int(pesel[2:4]) <= 12 and int(pesel[:2]) <= 60):
            #w datach 1800-1899 do miesiaca dodaje sie 80
            #wykluczajace w kolejnosci: zly kod, urodzony w latach 1800-1899, (urodzony w latach 1900-1999, ale rok <= 60)
            self.saldo = 0
        else:
            if len(kod_rabatowy[5:]) == 3:
                self.saldo = 50
            else:
                self.saldo = 0
        ##################################

    #UDZIELANIE_KREDYTU
    def kredyt(self, kwota):
        if len(self.historia) < 3:
            print("Masz mniej niz 3 transakcje na koncie")
        elif all(x > 0 for x in self.historia[-3:]):
            self.saldo += kwota
        elif len(self.historia) < 5:
            print("Masz mniej niz 5 transkacji na koncie, a ostatnie 3 nie sa wplywami")
        elif sum(self.historia[-5:]) > kwota:
            self.saldo += kwota
    ##################################

class KontoFirmowe(Konto):
    def __init__(self, nazwa_firmy, nip):
        self.nazwa_firmy = nazwa_firmy
        if len(nip) != 10:
            self.nip = "Niepoprawny NIP"
        else:
            self.nip = nip