import unittest

from parameterized import parameterized

from ..BusinessAccount import KontoFirmowe

class TestBusinessAccount(unittest.TestCase):

    @parameterized.expand([
        ("nip_za_krotki", "123456789", "Niepoprawny NIP"),
        ("nip_za_dlugi", "12345678910", "Niepoprawny NIP"),
        ("nip_za_krotki", "1234567890", "1234567890")
    ])

    def test_nip_za_krotki(self, nazwa, nip, oczekiwane):
        konto_firmowe = KontoFirmowe("Firma", nip)
        self.assertEqual(konto_firmowe.nip, oczekiwane)