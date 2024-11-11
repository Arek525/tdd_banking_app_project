import unittest

from ..Konto import KontoOsobiste

class LoanTaking(unittest.TestCase):

    def setUp(self):
        self.konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        self.konto_osob.saldo = 1000
        self.kwota_kredytu = 1000
        self.konto_osob.kredyt(self.kwota_kredytu)


    def test_kredyt_udzielany_3_ost_to_tylko_wplaty_i_wyst_suma(self):
        self.konto_osob.historia = [100, 200, 100, 100, 100, 100]
        self.konto_osob.kredyt(self.kwota_kredytu)
        self.assertEqual(self.konto_osob.saldo, 1000 + self.kwota_kredytu, "Kredyt powinien zostac udzielony")

    def test_kredyt_udzielany_3_ost_to_tylko_wplaty_bez_wyst_sumy_w_5_ostatnich(self):
        self.konto_osob.historia = [100, 1, 1, 1, 1, 1]
        self.konto_osob.kredyt(self.kwota_kredytu)
        self.assertEqual(self.konto_osob.saldo, 1000 + self.kwota_kredytu, "Kredyt powinien zostac udzielony")

    def test_kredyt_udzielany_3_ost_to_nie_tylko_wplaty_ale_jest_wyst_suma_w_ost_5_transakcjach(self):
        self.konto_osob.historia = [100, 100, 100, 1000, 1000, 100, -1]
        self.konto_osob.kredyt(self.kwota_kredytu)
        self.assertEqual(self.konto_osob.saldo, 1000 + self.kwota_kredytu, "Kredyt powinien zostac udzielony")

    def test_kredyt_nie_udzielany_3_ost_to_nie_tylko_wplaty_brak_wyst_sumy_ale_jest_min_5_transakcji(self):
        self.konto_osob.historia = [100, 100, 100, 1, 100, 100, -1]
        self.konto_osob.kredyt(self.kwota_kredytu)
        self.assertEqual(self.konto_osob.saldo, 1000, "Kredyt nie powinien zostac udzielony")

    def test_kredyt_nie_udzielany_3_ost_to_nie_tylko_wplaty_brak_wyst_sumy_brak_min_5_transakcji(self):
        self.konto_osob.historia = [100, 100, -1]
        self.konto_osob.kredyt(self.kwota_kredytu)
        self.assertEqual(self.konto_osob.saldo, 1000, "Kredyt nie powinien zostac udzielony")

    def test_kredyt_nie_udzielany_nie_bylo_nawet_3_transakcji(self):
        self.konto_osob.historia = [100, -1]
        self.konto_osob.kredyt(self.kwota_kredytu)
        self.assertEqual(self.konto_osob.saldo, 1000, "Kredyt nie powinien zostac udzielony")