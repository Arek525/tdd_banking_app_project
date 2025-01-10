import unittest
from unittest.mock import MagicMock
from datetime import date
from ..Account import Konto
from ..PersonalAccount import PersonalAccount
from ..BusinessAccount import BusinessAccount
from ..SMTPClient import SMTPClient

class TestSendHistoryToEmail(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.konto_osobiste_testowe = PersonalAccount("Dariusz", "Joński", "12345678900")
        cls.konto_osobiste_testowe.przelew_przychodzacy(100)
        cls.konto_firmowe_testowe = BusinessAccount("firma", "12345678900")
        cls.konto_firmowe_testowe.przelew_przychodzacy(1000)
        cls.temat = f"Wyciąg z dnia: {date.today()}"
        cls.konto_osobiste_tekst = "Twoja historia konta to: [100]"
        cls.konto_firmowe_tekst = "Historia konta Twojej firmy to: [1000]"
        cls.smtp = SMTPClient()

    def test_send_history_personal_account_true(self):
        SMTPClient.send = MagicMock(return_value=True)
        result = self.konto_osobiste_testowe.send_history_to_email("example@gmail.com", self.smtp)
        self.assertTrue(result)
        SMTPClient.send.assert_called_once_with(self.temat, self.konto_osobiste_tekst, "example@gmail.com")

    def test_send_history_company_account_true(self):
        SMTPClient.send = MagicMock(return_value=True)
        result = self.konto_firmowe_testowe.send_history_to_email("example@gmail.com", self.smtp)
        self.assertTrue(result)
        SMTPClient.send.assert_called_once_with(self.temat, self.konto_firmowe_tekst, "example@gmail.com")

    def test_send_history_personal_account_false(self):
        SMTPClient.send = MagicMock(return_value=False)
        result = self.konto_osobiste_testowe.send_history_to_email("example@gmail.com", self.smtp)
        self.assertFalse(result)
        SMTPClient.send.assert_called_once_with(self.temat, self.konto_osobiste_tekst, "example@gmail.com")

    def test_send_history_company_account_false(self):
        SMTPClient.send = MagicMock(return_value=False)
        result = self.konto_firmowe_testowe.send_history_to_email("example@gmail.com", self.smtp)
        self.assertFalse(result)
        SMTPClient.send.assert_called_once_with(self.temat, self.konto_firmowe_tekst, "example@gmail.com")