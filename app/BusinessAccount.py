from .Account import Konto
from datetime import date
import requests
import os

class BusinessAccount(Konto):
    def __init__(self, nazwa_firmy, nip):
        super().__init__()
        self.nazwa_firmy = nazwa_firmy
        if len(nip) != 10:
            self.nip = nip
            print("Creating Business Account, nip length different from 10")
        else:
            if self.nip_validation(nip):
                self.nip = nip
                print("Creating Business Account, nip length equals 10")
            else:
                raise ValueError("Company not registered!!")

    def kredyt_firmowe(self, kwota_kredytu):
        if (self.saldo > 2 * kwota_kredytu) and any(przelew <= -1775 for przelew in self.historia):
            self.saldo += kwota_kredytu
        else:
            print("Nie mozna udzielic kredytu")

    def nip_validation(self, nip):
        api_url = os.getenv("BANK_APP_MF_URL", "https://wl-test.mf.gov.pl")
        today = str(date.today())
        endpoint = f"{api_url}/api/search/nip/{nip}?date={today}"
        return requests.get(endpoint).status_code == 200
