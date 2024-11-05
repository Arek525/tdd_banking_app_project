import unittest

from ..Konto import Konto, KontoOsobiste, KontoFirmowe

class TestCreateBankAccount(unittest.TestCase):

    #IMIE I NAZWISKO WIELKIE LITERY
    def test_imie_i_nazwisko_duze(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(konto.imie + konto.nazwisko, "DariuszJanuszewski", "Nazwisko musi zaczynać się wielką literą!")

    def test_imie_male(self):
        konto = KontoOsobiste("dariusz", "Januszewski", "81060884337")
        self.assertEqual(konto.imie, "Dariusz", "Imie musi zaczynać się wielką literą!")

    def test_nazwisko_male(self):
        konto = KontoOsobiste("Dariusz", "januszewski", "81060884337")
        self.assertEqual(konto.nazwisko, "Januszewski", "Nazwisko musi zaczynać się wielką literą!")

    def test_imie_i_nazwisko_male(self):
        konto = KontoOsobiste("dariusz", "januszewski", "81060884337")
        self.assertEqual(konto.imie + konto.nazwisko, "DariuszJanuszewski", "Imie i nazwisko musi zaczynać się wielką literą!")
    ###############################################################

    ##PESEL
    def test_prawidlowy_pesel(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(len(konto.pesel), 11, "Niepoprawny pesel")

    def test_nieprawidlowy_pesel(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "123")
        self.assertEqual(konto.pesel, "Niepoprawny pesel!")
    ###############################################################

    #KOD_RABATOWY(z ograniczeniem dla seniorów (<=1960r.))
    def test_konto_bez_kodu(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "81060884337")
        self.assertEqual(konto.saldo, 0, "Powinno być 0zł!")

    def test_konto_prawidlowy_kod_przysluguje(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "61050596332", "PROM_ABC")
        self.assertEqual(konto.saldo, 50, "Powinno być 50zł!")

    def test_konto_prawidlowy_kod_nie_przysluguje(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "12050551818", "PROM_ABC")
        self.assertEqual(konto.saldo, 0, "Powinno być 0zł!")

    def test_konto_nieprawidlowy_kod_przysluguje(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "69050578716", "PROM_ABCD")
        self.assertEqual(konto.saldo, 0, "Powinno byc 0zł!")

    def test_konto_nieprawidlowy_kod_nie_przysluguje(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        self.assertEqual(konto.saldo, 0, "Powinno byc 0zł!")
    ###############################################################



class TestTransfers(unittest.TestCase):
    def test_przelew_przychodzacy(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        historia_przed = []
        konto.saldo = saldo_przed = 100
        kwota = 100
        konto.przelew_przychodzacy(kwota)
        self.assertEqual(konto.saldo, saldo_przed + kwota, "Saldo się nie zgadza")
        self.assertEqual(konto.historia, historia_przed + [kwota])

    def test_przelew_wychodzacy_za_malo(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        konto.saldo = saldo_przed = 50
        kwota = 500
        konto.przelew_wychodzacy(kwota)
        self.assertEqual(konto.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow")

    def test_przelew_wychodzacy_wystarczajaco(self):
        konto = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        kwota = 100
        konto.saldo = saldo_przed = 150
        konto.historia = []
        konto.przelew_wychodzacy(kwota)
        self.assertEqual(konto.saldo, saldo_przed - kwota, "Przelew mógł zostać zrealizowany")
        self.assertEqual(konto.historia, [-kwota])

    def test_przelew_wychodzacy_ekspresowy_wystarczajaco(self):
        konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        konto_firm = KontoFirmowe("firma", "1234567890")
        konto_firm.historia = []
        konto_osob.historia = []
        kwota = 150
        konto_osob.saldo = konto_firm.saldo = saldo_przed = 150#sprawdzany warunek brzegowy (kwota = saldo), pozostanie debet
        konto_osob.przelew_wychodzacy_ekspresowy(kwota)
        konto_firm.przelew_wychodzacy_ekspresowy(kwota)
        self.assertEqual(konto_osob.saldo, saldo_przed - kwota - 1, "Przelew mógł zostać zrealizowany")#opłata za ekspres - 1zł
        self.assertEqual(konto_firm.saldo, saldo_przed - kwota - 5, "Przelew mógł zostać zrealizowany")#opłata za ekspres - 5zł
        self.assertEqual(konto_firm.historia, [-kwota, -5])
        self.assertEqual(konto_osob.historia,  [-kwota, -1])

    def test_przelew_wychodzacy_ekspresowy_za_malo(self):
        konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        konto_firm = KontoFirmowe("firma", "1234567890")
        kwota = 200
        konto_osob.saldo = konto_firm.saldo = saldo_przed = 150
        konto_osob.przelew_wychodzacy_ekspresowy(kwota)
        konto_firm.przelew_wychodzacy_ekspresowy(kwota)
        self.assertEqual(konto_osob.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow(osobiste)")
        self.assertEqual(konto_firm.saldo, saldo_przed, "Nie mozna bylo dokonac przelewu, za malo srodkow(firmowe)")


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

class UdzielanieKredytu(unittest.TestCase):
    def test_kredyt_udzielany_byly_ost_3_wplaty_i_wyst_suma(self):
        konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        kwota_kredytu = 500
        konto_osob.saldo = 1000
        konto_osob.historia = [100, 200, 100, 100, 100, 100]
        konto_osob.kredyt(kwota_kredytu)
        self.assertEqual(konto_osob.saldo, 1000 + kwota_kredytu, "Kredyt powinien zostac udzielony")

    def test_kredyt_udzielany_byly_ost_3_wplaty_bez_wyst_sumy(self):
        konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        kwota_kredytu = 1000
        konto_osob.saldo = 1000
        konto_osob.historia = [100, 100, 100, 100, 100, 1]
        konto_osob.kredyt(kwota_kredytu)
        self.assertEqual(konto_osob.saldo, 1000 + kwota_kredytu, "Kredyt powinien zostac udzielony")

    def test_kredyt_udzielany_nie_bylo_ost_3_wplat_jest_wyst_suma_i_jest_min_5_transakcji(self):
        konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        kwota_kredytu = 500
        konto_osob.historia = [100, 100, 100, 1000, 100, 100, -1]
        konto_osob.saldo = 1000
        konto_osob.kredyt(kwota_kredytu)
        self.assertEqual(konto_osob.saldo, 1000 + kwota_kredytu, "Kredyt powinien zostac udzielony")

    def test_kredyt_nie_udzielany_nie_bylo_ost_3_wplat_ani_wyst_sumy_ale_jest_min_5_transakcji(self):
        konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        kwota_kredytu = 500
        konto_osob.historia = [100, 100, 100, 1, 100, 100, -1]
        konto_osob.saldo = 1000
        konto_osob.kredyt(kwota_kredytu)
        self.assertEqual(konto_osob.saldo, 1000, "Kredyt nie powinien zostac udzielony")

    def test_kredyt_nie_udzielany_nie_bylo_ost_3_wplat_ani_wyst_sumy_brak_min_5_transakcji(self):
        konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        kwota_kredytu = 500
        konto_osob.historia = [100, 100, -1]
        konto_osob.saldo = 1000
        konto_osob.kredyt(kwota_kredytu)
        self.assertEqual(konto_osob.saldo, 1000, "Kredyt nie powinien zostac udzielony")

    def test_kredyt_nie_udzielany_nie_bylo_nawet_3_transakcji(self):
        konto_osob = KontoOsobiste("Dariusz", "Januszewski", "51050519851", "PROM_ABCD")
        kwota_kredytu = 500
        konto_osob.historia = [100, -1]
        konto_osob.saldo = 1000
        konto_osob.kredyt(kwota_kredytu)
        self.assertEqual(konto_osob.saldo, 1000, "Kredyt nie powinien zostac udzielony")