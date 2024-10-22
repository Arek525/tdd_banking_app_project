import unittest

from ..Konto import Konto

class TestCreateBankAccount(unittest.TestCase):

    #IMIE I NAZWISKO WIELKIE LITERY
    def test_imie_i_nazwisko_duze(self):
        konto = Konto("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(konto.imie + konto.nazwisko, "DariuszJanuszewski", "Nazwisko musi zaczynać się wielką literą!")

    def test_imie_male(self):
        konto = Konto("dariusz", "Januszewski", "81060884337")
        self.assertEqual(konto.imie, "Dariusz", "Imie musi zaczynać się wielką literą!")

    def test_nazwisko_male(self):
        konto = Konto("Dariusz", "januszewski", "81060884337")
        self.assertEqual(konto.nazwisko, "Januszewski", "Nazwisko musi zaczynać się wielką literą!")

    def test_imie_i_nazwisko_male(self):
        konto = Konto("dariusz", "januszewski", "81060884337")
        self.assertEqual(konto.imie + konto.nazwisko, "DariuszJanuszewski", "Imie i nazwisko musi zaczynać się wielką literą!")
    ###############################################################

    ##PESEL
    def test_prawidlowy_pesel(self):
        konto = Konto("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(len(konto.pesel), 11, "Niepoprawny pesel")

    def test_nieprawidlowy_pesel(self):
        konto = Konto("Dariusz", "Januszewski", "123")
        self.assertEqual(konto.pesel, "Niepoprawny pesel!")
    ###############################################################

    #KOD_RABATOWY(z ograniczeniem dla seniorów (<=1960r.))
    def test_konto_bez_kodu(self):
        konto = Konto("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(konto.saldo, 0, "Powinno być 0zł!")

    def test_konto_prawidlowy_kod_przysluguje(self):
        konto = Konto("Dariusz", "Januszewski", "61050596332", "PROM_ABC")
        self.assertEqual(konto.saldo, 50, "Powinno być 50zł!")

    def test_konto_prawidlowy_kod_nie_przysluguje(self):
        konto = Konto("Dariusz", "Januszewski", "12050551818", "PROM_ABC")
        self.assertEqual(konto.saldo, 0, "Powinno być 0zł!")

    def test_konto_nieprawidlowy_kod_przysluguje(self):
        konto = Konto("Dariusz", "Januszewski", "69050578716", "PROM_ABCD")
        self.assertEqual(konto.saldo, 0, "Powinno byc 0zł!")

    def test_konto_nieprawidlowy_kod_nie_przysluguje(self):
        konto = Konto("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        self.assertEqual(konto.saldo, 0, "Powinno byc 0zł!")
    ###############################################################

class TestTransfers(unittest.TestCase):
    def test_przelew_przychodzacy(self):
        konto = Konto("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        konto.saldo = saldo_przed = 100
        kwota = 100
        Konto.przelew_przychodzacy(konto, kwota)
        self.assertEqual(konto.saldo, saldo_przed + kwota, "Saldo się nie zgadza")

    def test_przelew_wychodzacy_za_malo(self):
        konto = Konto("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        konto.saldo = saldo_przed = 50
        kwota = 500
        Konto.przelew_wychodzacy(konto, kwota)
        self.assertEqual(konto.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow")

    def test_przelew_wychodzacy_wystarczajaco(self):
        konto = Konto("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        kwota = 100
        konto.saldo = saldo_przed = 150
        Konto.przelew_wychodzacy(konto, kwota)
        self.assertEqual(konto.saldo, saldo_przed - kwota, "Przelew mógł zostać zrealizowany")
