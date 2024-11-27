import unittest

from parameterized import parameterized

from ..PersonalAccount import PersonalAccount

class LoanTakingPersonalAccount(unittest.TestCase):

    def setUp(self):
        self.konto_osob = PersonalAccount("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        self.konto_osob.saldo = 1000
        self.kwota_kredytu = 1000

    @parameterized.expand([
        ("test_kredyt_udzielany_3_ost_to_tylko_wplaty_i_wyst_suma", [100, 200, 100, 100, 100, 100], 2000),
        ("test_kredyt_udzielany_3_ost_to_tylko_wplaty_bez_wyst_sumy_w_5_ostatnich", [100, 1, 1, 1, 1, 1], 2000),
        ("test_kredyt_udzielany_3_ost_to_nie_tylko_wplaty_ale_jest_wyst_suma_w_ost_5_transakcjach", [100, 100, 100, 1000, 1000, 100, -1], 2000),
        ("test_kredyt_nie_udzielany_3_ost_to_nie_tylko_wplaty_brak_wyst_sumy_ale_jest_min_5_transakcji", [100, 100, 100, 1, 100, 100, -1], 1000),
        ("test_kredyt_nie_udzielany_3_ost_to_nie_tylko_wplaty_brak_wyst_sumy_brak_min_5_transakcji", [100, 100, -1], 1000),
        ("test_kredyt_nie_udzielany_nie_bylo_nawet_3_transakcji", [100, -1], 1000)
    ])

    def test_kredyt_osobowe(self, nazwa, historia, oczekiwane):
        self.konto_osob.historia = historia
        self.konto_osob.kredyt_osobiste(self.kwota_kredytu)
        self.assertEqual(self.konto_osob.saldo, oczekiwane)