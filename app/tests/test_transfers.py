import unittest

from ..PersonalAccount import PersonalAccount
from ..BusinessAccount import BusinessAccount

class TestTransfers(unittest.TestCase):

    def setUp(self):
        self.konto_osob = PersonalAccount("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        self.konto_firm = BusinessAccount("firma", "12345678900")
        self.konto_firm.historia = []
        self.konto_osob.historia = []
        self.kwota = 100

    def test_przelew_przychodzacy(self):
        self.konto_osob.saldo = saldo_przed = 100
        self.konto_osob.przelew_przychodzacy(self.kwota)
        self.assertEqual(self.konto_osob.saldo, saldo_przed + self.kwota, "Saldo się nie zgadza")
        self.assertEqual(self.konto_osob.historia, [self.kwota])

    def test_przelew_wychodzacy_za_malo(self):
        self.konto_osob.saldo = saldo_przed = 50
        self.konto_osob.przelew_wychodzacy(self.kwota)
        self.assertEqual(self.konto_osob.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow")

    def test_przelew_wychodzacy_wystarczajaco(self):
        self.konto_osob.saldo = saldo_przed = 150
        self.konto_osob.przelew_wychodzacy(self.kwota)
        self.assertEqual(self.konto_osob.saldo, saldo_przed - self.kwota, "Przelew mógł zostać zrealizowany")
        self.assertEqual(self.konto_osob.historia, [-self.kwota])

    def test_przelew_wychodzacy_ekspresowy_wystarczajaco(self):
        self.konto_osob.saldo = self.konto_firm.saldo = saldo_przed = 100#sprawdzany warunek brzegowy (kwota = saldo), pozostanie debet
        self.konto_osob.przelew_wychodzacy_ekspresowy(self.kwota)
        self.konto_firm.przelew_wychodzacy_ekspresowy(self.kwota)
        self.assertEqual(self.konto_osob.saldo, saldo_przed - self.kwota - 1, "Przelew mógł zostać zrealizowany")#opłata za ekspres - 1zł
        self.assertEqual(self.konto_firm.saldo, saldo_przed - self.kwota - 5, "Przelew mógł zostać zrealizowany")#opłata za ekspres - 5zł
        self.assertEqual(self.konto_firm.historia, [-self.kwota, -5])
        self.assertEqual(self.konto_osob.historia,  [-self.kwota, -1])

    def test_przelew_wychodzacy_ekspresowy_za_malo(self):
        self.konto_osob.saldo = self.konto_firm.saldo = saldo_przed = 50
        self.konto_osob.przelew_wychodzacy_ekspresowy(self.kwota)
        self.konto_firm.przelew_wychodzacy_ekspresowy(self.kwota)
        self.assertEqual(self.konto_osob.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow(osobiste)")
        self.assertEqual(self.konto_firm.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow(firmowe)")