import unittest

from ..Konto import Konto

class TestCreateBankAccount(unittest.TestCase):

    def test_tworzenie_konta(self):
        pierwsze_konto = Konto("Dariusz", "Januszewski")
        self.assertEqual(pierwsze_konto.imie, pierwsze_konto.imie.capitalize(), "Imie musi zaczynac sie wielka litera")
        self.assertEqual(pierwsze_konto.nazwisko, pierwsze_konto.nazwisko.capitalize(), "Nazwisko musi zaczynac sie wielka litera")
        self.assertEqual(pierwsze_konto.imie, "Dariusz", "Imie nie zostało zapisane!")
        self.assertEqual(pierwsze_konto.nazwisko, "Januszewski", "Nazwisko nie zostało zapisane!")
        self.assertEqual(pierwsze_konto.saldo, 0, "Saldo nie jest zerowe!")

    #tutaj proszę dodawać nowe testy