import unittest
from ..AccountsRegistry import AccountsRegistry
from ..PersonalAccount import PersonalAccount
class TestAccountsRegistry(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.personal_account_1 = PersonalAccount("Dariusz", "Januszewski", "12345678910")
        cls.personal_account_2 = PersonalAccount("Dariusz", "Januszewski", "12345678910")

    def setUp(self):
        AccountsRegistry.registry.clear() #czyścimy rejestr przed każdą kolejną funkcją

    def test_add_account(self):
        AccountsRegistry.add_account(self.personal_account_1)
        self.assertEqual(AccountsRegistry.registry[0], self.personal_account_1)

    def test_search_by_pesel_on_added(self):
        AccountsRegistry.add_account(self.personal_account_1)
        result = AccountsRegistry.search_by_pesel(self.personal_account_1.pesel)
        self.assertEqual(result.pesel, self.personal_account_1.pesel)

    def test_search_by_pesel_on_not_added(self):
        result = AccountsRegistry.search_by_pesel("1")
        self.assertEqual(result, None)

    def test_accounts_count(self):
        AccountsRegistry.add_account(self.personal_account_1)
        AccountsRegistry.add_account(self.personal_account_2)
        self.assertEqual(AccountsRegistry.accounts_count(), 2)

    def test_delete_exist_account(self):
        AccountsRegistry.add_account(self.personal_account_1)
        AccountsRegistry.delete_account(self.personal_account_1.pesel)
        self.assertEqual(AccountsRegistry.accounts_count(), 0)

    def test_delete_non_existing_account(self):
        AccountsRegistry.delete_account(self.personal_account_1.pesel)
        self.assertEqual(AccountsRegistry.accounts_count(), 0)