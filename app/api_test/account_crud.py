#Rozdzieliłem testowanie CRUDu na tworzenie, usuwanie i resztę, aby najpierw mieć pewność, że działa tworzenie konta,
#potem mieć pewnośc, że działa jego usuwanie, aby na koniec móc korzystać z obydwu funkcji w testowaniu reszty CRUDu.
#W przeciwnym wypadku używałbym np. w setUp czy tearDown funkcji której jeszcze nie przetestowałem, co byłoby nielogiczne.

import unittest
from http.client import responses

import requests
from urllib3 import request

class TestAccountCRUD(unittest.TestCase):

    sample_account = {
        "imie": "Karol",
        "nazwisko": "Nawrocki",
        "pesel": "98745612312"
    }

    BASE_URL = "http://127.0.0.1:5000"

    def setUp(self):
        requests.post(f"{self.BASE_URL}/api/accounts", json=self.sample_account)

    def tearDown(self):
        requests.delete(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}", json=self.sample_account)

    def test_get_existent_account_by_pesel(self):
        response = requests.get(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["imie"], "Karol")

    def test_get_non_existent_account_by_pesel(self):
        pesel = "1"
        response = requests.get(f"{self.BASE_URL}/api/accounts/{pesel}")
        self.assertEqual(response.status_code, 404)
        self.assertIn("Account not found", response.json().get("error"))

    def test_accounts_count(self):
        response = requests.get(f"{self.BASE_URL}/api/accounts/count")
        self.assertEqual(response.json()["count"], 1)

    def test_update_existent_account_first_name(self):
        data = {"imie": "Andrzej"}
        response = requests.patch(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}", json=data)
        self.assertEqual(response.status_code, 200)

        #sprawdzanie po aktualizacji
        updated = requests.get(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}").json()
        self.assertEqual(updated["imie"], "Andrzej")
        self.assertEqual(updated["nazwisko"], "Nawrocki")

    def test_update_existent_account_last_name(self):
        data = {"nazwisko": "Duda"}
        response = requests.patch(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}", json=data)
        self.assertEqual(response.status_code, 200)

        # sprawdzanie po aktualizacji
        updated = requests.get(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}").json()
        self.assertEqual(updated["imie"], "Karol")
        self.assertEqual(updated["nazwisko"], "Duda")

    def test_update_existent_account_first_and_last_name(self):
        data = {
            "imie": "Robert",
            "nazwisko": "Lewandowski"
        }
        response = requests.patch(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}", json=data)
        self.assertEqual(response.status_code, 200)

        # sprawdzanie po aktualizacji
        updated = requests.get(f"{self.BASE_URL}/api/accounts/{self.sample_account['pesel']}").json()
        self.assertEqual(updated["imie"], "Robert")
        self.assertEqual(updated["nazwisko"], "Lewandowski")


    def test_update_non_existent_account(self):
        pesel = "1"
        data = {"nazwisko": "Duda"}
        response = requests.patch(f"{self.BASE_URL}/api/accounts/{pesel}", json=data)
        self.assertEqual(response.status_code, 404)