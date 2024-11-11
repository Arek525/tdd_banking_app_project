import unittest

from ..Konto import KontoOsobiste, KontoFirmowe

class TestCreateBankAccount(unittest.TestCase):

    #IMIE I NAZWISKO WIELKIE LITERY
    def test_imie_i_nazwisko_duze(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(konto.imie + konto.nazwisko, "DariuszJanuszewski", "Nazwisko musi zaczynać się wielką literą!")

    def test_imie_male(self):
        konto = KontoOsobiste("dariusz", "Januszewski", "81060884337")
        self.assertEqual(konto.imie, "Dariusz", "Imie musi zaczynać się wielką literą!")

    def test_nazwisko_male(self):
        konto = KontoOsobiste("Dariusz", "januszewski", "81060884337")
        self.assertEqual(konto.nazwisko, "Januszewski", "Nazwisko musi zaczynać się wielką literą!")

    def test_imie_i_nazwisko_male(self):
        konto = KontoOsobiste("dariusz", "januszewski", "81060884337")
        self.assertEqual(konto.imie + konto.nazwisko, "DariuszJanuszewski", "Imie i nazwisko musi zaczynać się wielką literą!")
    ###############################################################

    ##PESEL
    def test_prawidlowy_pesel(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(len(konto.pesel), 11, "Niepoprawny pesel")

    def test_nieprawidlowy_pesel(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "123")
        self.assertEqual(konto.pesel, "Niepoprawny pesel!")
    ###############################################################

    #KOD_RABATOWY(z ograniczeniem dla seniorów (<=1960r.))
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
