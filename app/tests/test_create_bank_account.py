import unittest

from parameterized import parameterized

from ..PersonalAccount import KontoOsobiste

class TestCreateBankAccount(unittest.TestCase):

    @parameterized.expand([
        ("test_imie_i_nazwisko_duze", "Dariusz", "Januszewski", "DariuszJanuszewski"),
        ("test_imie_male", "dariusz", "Januszewski", "DariuszJanuszewski"),
        ("test_nazwisko_male", "Dariusz", "januszewski", "DariuszJanuszewski"),
        ("test_imie_i_nazwisko_male", "dariusz", "januszewski", "DariuszJanuszewski")
    ])

    def test_imie_i_nazwisko_z_wielkich_liter(self, nazwa, imie, nazwisko, oczekiwane):
        self.konto = KontoOsobiste(imie, nazwisko, "81060884337")
        self.assertEqual(self.konto.imie + self.konto.nazwisko, oczekiwane)


    ##PESEL
    def test_prawidlowy_pesel(self):
        self.konto = KontoOsobiste("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(len(self.konto.pesel), 11, "Niepoprawny pesel")

    def test_nieprawidlowy_pesel(self):
        self.konto = KontoOsobiste("Dariusz", "Januszewski", "123")
        self.assertEqual(self.konto.pesel, "Niepoprawny pesel!")
    ###############################################################


    # KOD_RABATOWY(z ograniczeniem dla seniorów (<=1960r.))
    def test_konto_bez_kodu(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(konto.saldo, 0, "Powinno być 0zł!")

    def test_konto_prawidlowy_kod_przysluguje(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "61050596332", "PROM_ABC")
        self.assertEqual(konto.saldo, 50, "Powinno być 50zł!")

    def test_konto_prawidlowy_kod_nie_przysluguje(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "12050551818", "PROM_ABC")
        self.assertEqual(konto.saldo, 0, "Powinno być 0zł!")

    def test_konto_nieprawidlowy_kod_przysluguje(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "69050578716", "PROM_ABCD")
        self.assertEqual(konto.saldo, 0, "Powinno byc 0zł!")

    def test_konto_nieprawidlowy_kod_nie_przysluguje(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        self.assertEqual(konto.saldo, 0, "Powinno byc 0zł!")
    ###############################################################