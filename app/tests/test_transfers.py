import unittest

from ..Konto import KontoOsobiste, KontoFirmowe

class TestTransfers(unittest.TestCase):

    def test_przelew_przychodzacy(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        konto.historia = []
        konto.saldo = saldo_przed = 100
        kwota = 100
        konto.przelew_przychodzacy(kwota)
        self.assertEqual(konto.saldo, saldo_przed + kwota, "Saldo się nie zgadza")
        self.assertEqual(konto.historia, [kwota])

    def test_przelew_wychodzacy_za_malo(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        konto.saldo = saldo_przed = 50
        kwota = 500
        konto.przelew_wychodzacy(kwota)
        self.assertEqual(konto.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow")

    def test_przelew_wychodzacy_wystarczajaco(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        kwota = 100
        konto.saldo = saldo_przed = 150
        konto.historia = []
        konto.przelew_wychodzacy(kwota)
        self.assertEqual(konto.saldo, saldo_przed - kwota, "Przelew mógł zostać zrealizowany")
        self.assertEqual(konto.historia, [-kwota])

    def test_przelew_wychodzacy_ekspresowy_wystarczajaco(self):
        konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        konto_firm = KontoFirmowe("firma", "1234567890")
        konto_firm.historia = []
        konto_osob.historia = []
        kwota = 150
        konto_osob.saldo = konto_firm.saldo = saldo_przed = 150#sprawdzany warunek brzegowy (kwota = saldo), pozostanie debet
        konto_osob.przelew_wychodzacy_ekspresowy(kwota)
        konto_firm.przelew_wychodzacy_ekspresowy(kwota)
        self.assertEqual(konto_osob.saldo, saldo_przed - kwota - 1, "Przelew mógł zostać zrealizowany")#opłata za ekspres - 1zł
        self.assertEqual(konto_firm.saldo, saldo_przed - kwota - 5, "Przelew mógł zostać zrealizowany")#opłata za ekspres - 5zł
        self.assertEqual(konto_firm.historia, [-kwota, -5])
        self.assertEqual(konto_osob.historia,  [-kwota, -1])

    def test_przelew_wychodzacy_ekspresowy_za_malo(self):
        konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        konto_firm = KontoFirmowe("firma", "1234567890")
        kwota = 200
        konto_osob.saldo = konto_firm.saldo = saldo_przed = 150
        konto_osob.przelew_wychodzacy_ekspresowy(kwota)
        konto_firm.przelew_wychodzacy_ekspresowy(kwota)
        self.assertEqual(konto_osob.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow(osobiste)")
        self.assertEqual(konto_firm.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow(firmowe)")