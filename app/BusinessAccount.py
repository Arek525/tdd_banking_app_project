from .Account import Konto

class BusinessAccount(Konto):
    def __init__(self, nazwa_firmy, nip):
        self.nazwa_firmy = nazwa_firmy
        if len(nip) != 10:
            self.nip = "Niepoprawny NIP"
        else:
            self.nip = nip

    def kredyt_firmowe(self, kwota_kredytu):
        if (self.saldo > 2 * kwota_kredytu) and any(przelew <= -1775 for przelew in self.historia):
            self.saldo += kwota_kredytu
        else:
            print("Nie mozna udzielic kredytu")