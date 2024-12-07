import unittest
from http.client import responses

import requests
from urllib3 import request

class TestCreatingAccount(unittest.TestCase):

    sample_account = {
        "imie": "Karol",
        "nazwisko": "Nawrocki",
        "pesel": "98745612312"
    }

    BASE_URL = "http://127.0.0.1:5000"

    def test_create_account(self):
        response = requests.post(f"{self.BASE_URL}/api/accounts", json=self.sample_account)
        self.assertEqual(response.status_code, 201)
        self.assertIn("Account created", response.json().get("message"))