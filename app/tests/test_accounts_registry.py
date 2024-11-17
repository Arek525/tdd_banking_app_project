import unittest
from ..AccountsRegistry import AccountRegistry
from ..PersonalAccount import KontoOsobiste
class TestAccountsRegistry(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.personal_account_1 = KontoOsobiste("Dariusz", "Januszewski", "12345678910")
        cls.personal_account_2 = KontoOsobiste("Dariusz", "Januszewski", "12345678910")

    def setUp(self):
        AccountRegistry.registry.clear() #czyścimy rejestr przed każdą kolejną funkcją

    def test_add_account(self):
        AccountRegistry.add_account(self.personal_account_1)
        self.assertEqual(AccountRegistry.registry[0], self.personal_account_1)

    def test_search_by_pesel_on_added(self):
        AccountRegistry.add_account(self.personal_account_1)
        result = AccountRegistry.search_by_pesel(self.personal_account_1.pesel)
        self.assertEqual(result.pesel, self.personal_account_1.pesel)

    def test_search_by_pesel_on_not_added(self):
        result = AccountRegistry.search_by_pesel("1")
        self.assertEqual(result, None)

    def test_accounts_count(self):
        AccountRegistry.add_account(self.personal_account_1)
        AccountRegistry.add_account(self.personal_account_2)
        self.assertEqual(AccountRegistry.accounts_count(), 2)