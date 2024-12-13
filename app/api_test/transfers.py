from ..PersonalAccount import PersonalAccount
from ..AccountsRegistry import AccountsRegistry
import unittest
import requests

class TestApiTransfers(unittest.TestCase):

    BASE_URL = "http://127.0.0.1:5000"

    account = {
        "imie": "Dariusz",
        "nazwisko": "Szpakowski",
        "pesel": "12345678900"
    }

    requests.post(f"{BASE_URL}/api/accounts", json=account)

    def test_non_existent_pesel(self):
        response = requests.post(f"{self.BASE_URL}/api/accounts/123/transfer", json={"amount": 100, "type": "outgoing"})
        self.assertEqual(response.status_code, 404)
        self.assertIn("Account not found", response.json().get("error"))

    def test_incoming_transfer(self):
        response = requests.post(f"{self.BASE_URL}/api/accounts/12345678900/transfer", json={"amount": 1000, "type": "incoming"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("You received an incoming transfer", response.json().get("message"))

    def test_outgoing_transfer_succeeded(self):
        response = requests.post(f"{self.BASE_URL}/api/accounts/12345678900/transfer", json={"amount": 100, "type": "outgoing"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("The transfer was accepted for execution", response.json().get("message"))

    def test_outgoing_transfer_failed(self):
        response = requests.post(f"{self.BASE_URL}/api/accounts/12345678900/transfer", json={"amount": 10000, "type": "outgoing"})
        self.assertEqual(response.status_code, 422)
        self.assertIn("The transaction failed", response.json().get("error"))

    def test_express_transfer_succeeded(self):
        response = requests.post(f"{self.BASE_URL}/api/accounts/12345678900/transfer", json={"amount": 50, "type": "express"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("The transfer was accepted for execution", response.json().get("message"))

    def test_express_transfer_failed(self):
        response = requests.post(f"{self.BASE_URL}/api/accounts/12345678900/transfer", json={"amount": 10000, "type": "express"})
        self.assertEqual(response.status_code, 422)
        self.assertIn("The transaction failed", response.json().get("error"))

    def test_wrong_type_of_transfer(self):
        response = requests.post(f"{self.BASE_URL}/api/accounts/12345678900/transfer", json={"amount": 50, "type": "wrong"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("Wrong type of transfer", response.json().get("error"))