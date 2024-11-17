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
        from .PersonalAccount import KontoOsobiste #import tutaj, nie na górze, bo będzie błąd cykliczności importów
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