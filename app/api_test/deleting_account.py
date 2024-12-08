import unittest
from http.client import responses

import requests
from urllib3 import request

class TestDeletingAccount(unittest.TestCase):

    sample_account = {
        "imie": "Karol",
        "nazwisko": "Nawrocki",
        "pesel": "98745612312"
    }

    BASE_URL = "http://127.0.0.1:5000"

    def setUp(self):
        requests.post(f"{self.BASE_URL}/api/accounts", json=self.sample_account)

    def test_delete_existent_account(self):
        response = requests.delete(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}")
        self.assertEqual(response.status_code, 200)

        #sprawdzenie czy usunieto
        response = requests.get(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}")
        self.assertEqual(response.status_code, 404)

    def test_delete_non_existent_account(self):
        pesel = "1"
        response = requests.delete(f"{self.BASE_URL}/api/accounts/{pesel}")
        self.assertEqual(response.status_code, 404)