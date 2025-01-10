from .Account import Konto

class PersonalAccount(Konto):
    def __init__(self, imie, nazwisko, pesel, kod_rabatowy=None):
        super().__init__()
        # IMIE I NAZWISKO
        self.imie = imie.capitalize()
        self.nazwisko = nazwisko.capitalize()
        ##################################

        # PESEL
        if len(pesel) != 11:
            self.pesel = "Niepoprawny pesel!"
        else:
            self.pesel = pesel
        ##################################

        # KOD_RABATOWY(wykluczamy seniorów <= 1960r.)
        if kod_rabatowy is None:
            self.saldo = 0
        elif kod_rabatowy[:5] != "PROM_" or int(pesel[2:4]) >= 81 or (int(pesel[2:4]) <= 12 and int(pesel[:2]) <= 60):
            # w datach 1800-1899 do miesiaca dodaje sie 80
            # wykluczajace w kolejnosci: zly kod, urodzony w latach 1800-1899, (urodzony w latach 1900-1999, ale rok <= 60)
            self.saldo = 0
        else:
            if len(kod_rabatowy[5:]) == 3:
                self.saldo = 50
            else:
                self.saldo = 0
        ##################################

    # UDZIELANIE_KREDYTU
    def jesli_min_3_trans_to_czy_3_ost_sa_wyplyw(self):
        if len(self.historia) >= 3 and all(x > 0 for x in self.historia[-3:]):
            return True
        else:
            return False

    def jesli_min_5_trans_to_czy_suma_5_ostat_wieksza_niz_kredyt(self, kwota):
        if len(self.historia) >= 5 and sum(self.historia[-5:]) > kwota:
            return True
        else:
            return False

    def kredyt_osobiste(self, kwota):
        if self.jesli_min_3_trans_to_czy_3_ost_sa_wyplyw() or self.jesli_min_5_trans_to_czy_suma_5_ostat_wieksza_niz_kredyt(
                kwota):
            self.saldo += kwota
    ##################################