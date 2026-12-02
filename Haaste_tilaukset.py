# Verkkokaupan tilaushistoria.
# Ohjelmassa on tuotteet, ostoskori ja tilaushistoria.
# Valikon voi ajaa komennolla: python Haaste_tilaukset.py


class Tuote:
    def __init__(self, tunnus, nimi, hinta, saldo):
        self.tunnus = tunnus
        self.nimi = nimi
        self.hinta = hinta
        self.saldo = saldo


varasto = [
    Tuote(1, "Hiiri", 29.0, 20),
    Tuote(2, "Näppäimistö", 59.0, 15),
    Tuote(3, "Kuulokkeet", 89.0, 8),
]
kori = []       # lista riveistä: {"tuote": Tuote, "maara": määrä}
historia = []   # lista tilauksista, jokainen tilaus on lista rivejä
koodi = None    # voimassa oleva alennuskoodi


def hae_tuote(tunnus):
    for tuote in varasto:
        if tuote.tunnus == tunnus:
            return tuote
    return None


def lisaa_koriin(tunnus, maara):
    tuote = hae_tuote(tunnus)
    if tuote is None:
        return "Tuotetta ei ole."
    if maara <= 0:
        return "Määrän pitää olla suurempi kuin 0."
    for rivi in kori:
        if rivi["tuote"] == tuote:
            if rivi["maara"] + maara > tuote.saldo:
                return "Varastossa ei ole niin montaa."
            rivi["maara"] += maara
            return "OK"
    if maara > tuote.saldo:
        return "Varastossa ei ole niin montaa."
    kori.append({"tuote": tuote, "maara": maara})
    return "OK"


def muuta_maaraa(tunnus, uusi_maara):
    for rivi in kori:
        if rivi["tuote"].tunnus == tunnus:
            if uusi_maara <= 0 or uusi_maara > rivi["tuote"].saldo:
                return "Virheellinen määrä."
            rivi["maara"] = uusi_maara
            return "OK"
    return "Tuotetta ei ole korissa."


def rivin_summa(rivi):
    return rivi["tuote"].hinta * rivi["maara"]


def aseta_koodi(uusi):
    global koodi
    if uusi != "ALE10":
        return "Koodi ei kelpaa."
    koodi = uusi
    return "OK"


def alennettu(summa):
    # Koodi ALE10 antaa 10 % alennuksen, kun summa on vähintään 100 €.
    if koodi == "ALE10" and summa >= 100:
        return summa * 0.9
    return summa


def kori_summa():
    return alennettu(sum(rivin_summa(rivi) for rivi in kori))


def tilauksen_summa(tilaus):
    return alennettu(sum(rivin_summa(rivi) for rivi in tilaus))


def tee_tilaus():
    if not kori:
        return "Kori on tyhjä."
    for rivi in kori:
        rivi["tuote"].saldo -= rivi["maara"]
    historia.append(kori)
    kori.clear()
    return "OK"


def toista_edellinen():
    if not historia:
        return "Ei aiempaa tilausta."
    kori.clear()
    kori.extend(historia[-1])
    return "OK"


def muuta_hintaa(tunnus, uusi_hinta):
    tuote = hae_tuote(tunnus)
    if tuote is None:
        return "Tuotetta ei ole."
    tuote.hinta = uusi_hinta
    return "OK"


# --- Apufunktiot testejä varten. Jos muutat ohjelman rakennetta, pidä nämä toimivina. ---

def nollaa():
    global varasto, kori, historia, koodi
    varasto = [
        Tuote(1, "Hiiri", 29.0, 20),
        Tuote(2, "Näppäimistö", 59.0, 15),
        Tuote(3, "Kuulokkeet", 89.0, 8),
    ]
    kori = []
    historia = []
    koodi = None


def aseta_saldo(tunnus, saldo):
    hae_tuote(tunnus).saldo = saldo


def varastosaldo(tunnus):
    return hae_tuote(tunnus).saldo


def kori_rivit():
    return [(rivi["tuote"].tunnus, rivi["maara"]) for rivi in kori]


def historian_pituus():
    return len(historia)


def historia_rivit(i):
    return [(rivi["tuote"].tunnus, rivi["maara"]) for rivi in historia[i]]


def historia_summa(i):
    return tilauksen_summa(historia[i])


# --- Valikko ---

def nayta_tuotteet():
    for tuote in varasto:
        print(f"{tuote.tunnus}) {tuote.nimi}  {tuote.hinta:.2f} €  varastossa {tuote.saldo}")


def nayta_kori():
    if not kori:
        print("Kori on tyhjä.")
        return
    for rivi in kori:
        print(f"{rivi['tuote'].nimi} x {rivi['maara']} = {rivin_summa(rivi):.2f} €")
    if koodi:
        print(f"Alennuskoodi: {koodi}")
    print(f"Yhteensä {kori_summa():.2f} €")


def nayta_historia():
    if not historia:
        print("Ei aiempia tilauksia.")
        return
    for i, tilaus in enumerate(historia, start=1):
        print(f"Tilaus {i}:")
        for rivi in tilaus:
            print(f"  {rivi['tuote'].nimi} x {rivi['maara']}")
        print(f"  Yhteensä {tilauksen_summa(tilaus):.2f} €")


def kysy_luku(kehote):
    try:
        return float(input(kehote))
    except ValueError:
        return None


def valikko():
    while True:
        print()
        print("1) Näytä tuotteet  2) Lisää koriin  3) Muuta määrää  4) Näytä kori")
        print("5) Tee tilaus  6) Näytä historia  7) Toista edellinen tilaus")
        print("8) Muuta tuotteen hintaa  9) Alennuskoodi  0) Lopeta")
        valinta = input("Valinta: ")
        if valinta == "1":
            nayta_tuotteet()
        elif valinta == "2":
            tunnus, maara = kysy_luku("Tuotteen numero: "), kysy_luku("Määrä: ")
            if tunnus is None or maara is None:
                print("Anna numero.")
            else:
                print(lisaa_koriin(int(tunnus), int(maara)))
        elif valinta == "3":
            tunnus, maara = kysy_luku("Tuotteen numero: "), kysy_luku("Uusi määrä: ")
            if tunnus is None or maara is None:
                print("Anna numero.")
            else:
                print(muuta_maaraa(int(tunnus), int(maara)))
        elif valinta == "4":
            nayta_kori()
        elif valinta == "5":
            print(tee_tilaus())
        elif valinta == "6":
            nayta_historia()
        elif valinta == "7":
            print(toista_edellinen())
        elif valinta == "8":
            tunnus, hinta = kysy_luku("Tuotteen numero: "), kysy_luku("Uusi hinta: ")
            if tunnus is None or hinta is None:
                print("Anna numero.")
            else:
                print(muuta_hintaa(int(tunnus), hinta))
        elif valinta == "9":
            print(aseta_koodi(input("Koodi: ")))
        elif valinta == "0":
            break


if __name__ == "__main__":
    valikko()
