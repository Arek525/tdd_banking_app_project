import unittest

from parameterized import parameterized

from ..BusinessAccount import BusinessAccount

class LoanTakingBusinessAccount(unittest.TestCase):

    def setUp(self):
        self.konto_firm = BusinessAccount("firma", "12345678900")
        self.konto_firm.saldo = 1000

    @parameterized.expand([
        ("saldo_wystarcz_i_min_jeden_przelew_wych_na_min_1775", 300, [-1775], 1300),
        ("saldo_nie_wystarcz_ale_jest_min_jeden_przelew_wych_na_min_1775", 2000, [-1775], 1000),
        ("saldo_wystarcz_ale_brak_min_jednego_przelewu_wych_na_min_1775", 100, [-1000], 1000),
        ("saldo_nie_wystarcz_i_brak_min_jednego_przelewu_wych_na_min_1775", 2000, [-1000], 1000)
    ])

    def test_kredyt_firmowe(self, nazwa, kwota_kredytu, historia, oczekiwane):
        self.konto_firm.historia = historia
        self.konto_firm.kredyt_firmowe(kwota_kredytu)
        self.assertEqual(self.konto_firm.saldo, oczekiwane)
