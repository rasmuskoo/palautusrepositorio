def lue_luku(lue_syote):
    try:
        return int(lue_syote())
    except ValueError:
        return 0


class Komento:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._edellinen_arvo = 0

    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._laske()

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)

    def _laske(self):
        raise NotImplementedError


class Summa(Komento):
    def _laske(self):
        self._sovelluslogiikka.plus(lue_luku(self._lue_syote))


class Erotus(Komento):
    def _laske(self):
        self._sovelluslogiikka.miinus(lue_luku(self._lue_syote))


class Nollaus(Komento):
    def _laske(self):
        self._sovelluslogiikka.nollaa()


class Kumoa:
    def __init__(self, hae_edellinen_komento):
        self._hae_edellinen_komento = hae_edellinen_komento

    def suorita(self):
        edellinen = self._hae_edellinen_komento()
        if edellinen:
            edellinen.kumoa()
