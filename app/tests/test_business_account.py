import unittest
from unittest.mock import patch

from parameterized import parameterized

from ..BusinessAccount import BusinessAccount

class TestBusinessAccount(unittest.TestCase):

    @parameterized.expand([
        ("nip_krotszy_niz_10", "123456789", "123456789"),
        ("nip_dluzszy_niz_10", "12345678910", "12345678910"),
    ])

    def test_dlugosc_nipu_rozna_od_10(self, nazwa, nip, oczekiwane):
        konto_firmowe = BusinessAccount("Firma", nip)
        self.assertEqual(konto_firmowe.nip, oczekiwane)

    @patch("requests.get")
    def test_dlugosc_nipu_rowna_10_i_nip_zarejestrowany(self, mock_get):
        mock_get.return_value.status_code = 200
        nip = "8461627563"
        konto_firmowe = BusinessAccount("Firma", nip)
        self.assertEqual(konto_firmowe.nip, "8461627563")
        mock_get.assert_called_once()

    @patch("requests.get")
    def test_dlugosc_nipu_rowna_10_i_nip_niezarejestrowany(self, mock_get):
        mock_get.return_value.status_code = 400
        nip = "8461627561"
        with self.assertRaises(ValueError) as context:
            BusinessAccount("Firma", nip)
        self.assertEqual(str(context.exception), "Company not registered!!")
        mock_get.assert_called_once()