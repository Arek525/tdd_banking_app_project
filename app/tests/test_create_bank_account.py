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
        self.assertEqual(pierwsze_konto.pesel, "81060884337", "PESEL nie został podany")
        self.assertEqual(len(pierwsze_konto.pesel), 11, "Niepoprawny pesel!")

    #tutaj proszę dodawać nowe testy