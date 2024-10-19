import unittest

from ..Konto import Konto

class TestCreateBankAccount(unittest.TestCase):

    def test_tworzenie_konta(self):
        pierwsze_konto = Konto("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(pierwsze_konto.imie, pierwsze_konto.imie.capitalize(), "Imie musi zaczynać sie wielka litera")
        self.assertEqual(pierwsze_konto.nazwisko, pierwsze_konto.nazwisko.capitalize(), "Nazwisko musi zaczynać się wielką literą")
        self.assertEqual(pierwsze_konto.imie, "Dariusz", "Imie nie zostało zapisane!")
        self.assertEqual(pierwsze_konto.nazwisko, "Januszewski", "Nazwisko nie zostało zapisane!")
        self.assertEqual(pierwsze_konto.saldo, 0, "Saldo nie jest zerowe!")

    ##PESEL
    def test_prawidlowy_pesel(self):
        konto = Konto("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(len(konto.pesel), 11, "Niepoprawny pesel")

    def test_nieprawidlowy_pesel(self):
        konto = Konto("Dariusz", "Januszewski", "123")
        self.assertEqual(konto.pesel, "Niepoprawny pesel!")
    ###############################################################

    #KOD_RABATOWY
    def test_konto_bez_kodu(self):
        konto = Konto("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(konto.saldo, 0, "Powinno być 0zł!")

    def test_konto_prawidlowy_kod(self):
        konto = Konto("Dariusz", "Januszewski", "81060884337", "PROM_ABC")
        self.assertEqual(konto.saldo, 50, "Powinno być 50zł!")

    def test_konto_nieprawidlowy_kod(self):
        konto = Konto("Dariusz", "Januszewski", "81060884337", "PROM_ABCD")
        self.assertEqual(konto.saldo, 0, "Powinno byc 0zł!")
    ###############################################################