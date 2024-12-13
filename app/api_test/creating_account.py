import unittest
from http.client import responses

import requests
from urllib3 import request

class TestCreatingAccount(unittest.TestCase):
    BASE_URL = "http://127.0.0.1:5000"

    sample_account = {
        "imie": "Karol",
        "nazwisko": "Nawrocki",
        "pesel": "98745612312"
    }

    def tearDown(self):
        requests.delete(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}", json=self.sample_account)

    def test_create_account_with_a_new_pesel(self):
        response = requests.post(f"{self.BASE_URL}/api/accounts", json=self.sample_account)
        self.assertEqual(response.status_code, 201)
        self.assertIn("Account created", response.json().get("message"))

    def test_create_account_with_an_already_used_pesel(self):
        requests.post(f"{self.BASE_URL}/api/accounts", json=self.sample_account)
        response = requests.post(f"{self.BASE_URL}/api/accounts", json=self.sample_account)
        self.assertEqual(response.status_code, 409)
        self.assertIn("Pesel is already in database.", response.json().get("error"))
        requests.delete(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}", json=self.sample_account)