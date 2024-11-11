import unittest

from ..Konto_osobiste import KontoOsobiste
from ..Konto_firmowe import KontoFirmowe

class TestTransfers(unittest.TestCase):

    def setUp(self):
        self.konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        self.konto_firm = KontoFirmowe("firma", "1234567890")

    def test_przelew_przychodzacy(self):
        self.konto_osob.historia = []
        self.konto_osob.saldo = saldo_przed = 100
        kwota = 100
        self.konto_osob.przelew_przychodzacy(kwota)
        self.assertEqual(self.konto_osob.saldo, saldo_przed + kwota, "Saldo się nie zgadza")
        self.assertEqual(self.konto_osob.historia, [kwota])

    def test_przelew_wychodzacy_za_malo(self):
        self.konto_osob.saldo = saldo_przed = 50
        kwota = 500
        self.konto_osob.przelew_wychodzacy(kwota)
        self.assertEqual(self.konto_osob.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow")

    def test_przelew_wychodzacy_wystarczajaco(self):
        kwota = 100
        self.konto_osob.saldo = saldo_przed = 150
        self.konto_osob.historia = []
        self.konto_osob.przelew_wychodzacy(kwota)
        self.assertEqual(self.konto_osob.saldo, saldo_przed - kwota, "Przelew mógł zostać zrealizowany")
        self.assertEqual(self.konto_osob.historia, [-kwota])

    def test_przelew_wychodzacy_ekspresowy_wystarczajaco(self):
        self.konto_firm.historia = []
        self.konto_osob.historia = []
        kwota = 150
        self.konto_osob.saldo = self.konto_firm.saldo = saldo_przed = 150#sprawdzany warunek brzegowy (kwota = saldo), pozostanie debet
        self.konto_osob.przelew_wychodzacy_ekspresowy(kwota)
        self.konto_firm.przelew_wychodzacy_ekspresowy(kwota)
        self.assertEqual(self.konto_osob.saldo, saldo_przed - kwota - 1, "Przelew mógł zostać zrealizowany")#opłata za ekspres - 1zł
        self.assertEqual(self.konto_firm.saldo, saldo_przed - kwota - 5, "Przelew mógł zostać zrealizowany")#opłata za ekspres - 5zł
        self.assertEqual(self.konto_firm.historia, [-kwota, -5])
        self.assertEqual(self.konto_osob.historia,  [-kwota, -1])

    def test_przelew_wychodzacy_ekspresowy_za_malo(self):
        kwota = 200
        self.konto_osob.saldo = self.konto_firm.saldo = saldo_przed = 150
        self.konto_osob.przelew_wychodzacy_ekspresowy(kwota)
        self.konto_firm.przelew_wychodzacy_ekspresowy(kwota)
        self.assertEqual(self.konto_osob.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow(osobiste)")
        self.assertEqual(self.konto_firm.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow(firmowe)")