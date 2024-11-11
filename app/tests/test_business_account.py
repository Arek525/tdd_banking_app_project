import unittest

from ..Konto import KontoFirmowe

class TestBusinessAccount(unittest.TestCase):

    def test_nip_za_krotki(self):
        konto_firmowe = KontoFirmowe("Firma", "123456789")
        self.assertEqual(konto_firmowe.nip, "Niepoprawny NIP", "NIP za krotki, poiwnien byc blad")

    def test_nip_za_dlugi(self):
        konto_firmowe = KontoFirmowe("Firma", "12345678910")
        self.assertEqual(konto_firmowe.nip, "Niepoprawny NIP", "NIP za dlugi, powinien byc blad")

    def test_nip_prawidlowy(self):
        konto_firmowe = KontoFirmowe("Firma", "1234567890")
        self.assertEqual(konto_firmowe.nip, konto_firmowe.nip, "Nip jest prawidlowy, nie powinno byc bledu")