from .SMTPClient import SMTPClient
from datetime import date

class Konto:

    def __init__(self):
        self.saldo = 0
        self.historia = []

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
        from .PersonalAccount import PersonalAccount
        if isinstance(self, PersonalAccount):
            fee = 1
        else:
            fee = 5

        if self.saldo < kwota:
            print(f"Nie można zrealizować przelewu, brakuje {kwota - self.saldo}zł")
        else:
            self.saldo = self.saldo - kwota - fee
            self.historia.append(-kwota)
            self.historia.append(-fee)

    def send_history_to_email(self, email_address, smtp: SMTPClient):
        from .PersonalAccount import PersonalAccount
        today = str(date.today())
        temat = f"Wyciąg z dnia: {today}"

        if isinstance(self, PersonalAccount):
            email_content = f"Twoja historia konta to: {self.historia}"
        else:
            email_content = f"Historia konta Twojej firmy to: {self.historia}"
        return smtp.send(temat, email_content, email_address)