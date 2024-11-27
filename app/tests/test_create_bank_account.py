import unittest

from parameterized import parameterized

from ..PersonalAccount import PersonalAccount

class TestCreateBankAccount(unittest.TestCase):

    @parameterized.expand([
        ("test_imie_i_nazwisko_duze", "Dariusz", "Januszewski", "DariuszJanuszewski"),
        ("test_imie_male", "dariusz", "Januszewski", "DariuszJanuszewski"),
        ("test_nazwisko_male", "Dariusz", "januszewski", "DariuszJanuszewski"),
        ("test_imie_i_nazwisko_male", "dariusz", "januszewski", "DariuszJanuszewski")
    ])

    def test_imie_i_nazwisko_z_wielkich_liter(self, nazwa, imie, nazwisko, oczekiwane):
        self.konto = PersonalAccount(imie, nazwisko, "81060884337")
        self.assertEqual(self.konto.imie + self.konto.nazwisko, oczekiwane)


    ##PESEL
    def test_prawidlowy_pesel(self):
        self.konto = PersonalAccount("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(len(self.konto.pesel), 11, "Niepoprawny pesel")

    def test_nieprawidlowy_pesel(self):
        self.konto = PersonalAccount("Dariusz", "Januszewski", "123")
        self.assertEqual(self.konto.pesel, "Niepoprawny pesel!")
    ###############################################################

    @parameterized.expand([
        ("konto_bez_kodu", "Dariusz", "Januszewski", "81060884337", None, 0),
        ("prawidlowy_kod_przysluguje", "Dariusz", "Januszewski", "61050596332", "PROM_ABC", 50),
        ("prawidlowy_kod_nie_przysluguje", "Dariusz", "Januszewski", "12050551818", "PROM_ABC", 0),
        ("nieprawidlowy_kod_przysluguje", "Dariusz", "Januszewski", "69050578716", "PROM_ABCD", 0),
        ("nieprawidlowy_kod_nie_przysluguje", "Dariusz", "Januszewski", "51050519851", "PROM_ABCD", 0)
    ])

    def test_kod(self, nazwa, imie, nazwisko, pesel, kod, oczekiwane_saldo):
        self.konto = PersonalAccount(imie, nazwisko, pesel, kod)
        self.assertEqual(self.konto.saldo, oczekiwane_saldo)