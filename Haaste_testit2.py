# Toinen testitiedosto ohjelmalle Haaste_tilaukset.py.
# Aja: python Haaste_testit2.py
# Tässä ovat kaikki testit 1-14. Testit 1-9 ovat samat kuin ensimmäisessä tiedostossa.
# Testit ajetaan järjestyksessä. Kun yksi testi epäonnistuu, ajo pysähtyy siihen.
# Korjaa virhe ja aja testit uudelleen.
import Haaste_tilaukset as m


def t1():
    m.nollaa()
    m.lisaa_koriin(1, 2)
    return (m.kori_rivit(), m.kori_summa()), ([(1, 2)], 58.0)


def t2():
    m.nollaa()
    m.lisaa_koriin(1, 2)
    m.lisaa_koriin(1, 3)
    return m.kori_rivit(), [(1, 5)]


def t3():
    m.nollaa()
    viesti = m.lisaa_koriin(1, 21)
    return (viesti, m.kori_rivit()), ("Varastossa ei ole niin montaa.", [])


def t4():
    m.nollaa()
    m.lisaa_koriin(1, 2)
    m.tee_tilaus()
    return (m.historian_pituus(), m.historia_rivit(0)), (1, [(1, 2)])


def t5():
    m.nollaa()
    m.lisaa_koriin(1, 2)
    m.tee_tilaus()
    m.toista_edellinen()
    m.muuta_maaraa(1, 5)
    return m.historia_rivit(0), [(1, 2)]


def t6():
    m.nollaa()
    m.lisaa_koriin(1, 2)
    m.tee_tilaus()
    m.toista_edellinen()
    m.tee_tilaus()
    return m.varastosaldo(1), 16


def t7():
    m.nollaa()
    m.lisaa_koriin(1, 2)
    m.tee_tilaus()
    m.toista_edellinen()
    m.lisaa_koriin(1, 1)
    return m.kori_rivit(), [(1, 3)]


def t8():
    m.nollaa()
    m.lisaa_koriin(1, 1)
    m.tee_tilaus()
    m.muuta_hintaa(1, 35.0)
    return m.historia_summa(0), 29.0


def t9():
    m.nollaa()
    m.lisaa_koriin(1, 1)
    m.tee_tilaus()
    m.muuta_hintaa(1, 35.0)
    m.toista_edellinen()
    return m.kori_summa(), 35.0


def _koodi_ostos():
    m.nollaa()
    m.lisaa_koriin(2, 1)
    m.lisaa_koriin(3, 1)
    m.aseta_koodi("ALE10")


def t10():
    _koodi_ostos()
    return m.kori_summa(), 133.2


def t11():
    _koodi_ostos()
    m.tee_tilaus()
    m.lisaa_koriin(3, 2)
    return m.kori_summa(), 178.0


def t12():
    _koodi_ostos()
    m.tee_tilaus()
    return m.historia_summa(0), 133.2


def t13():
    m.nollaa()
    m.lisaa_koriin(1, 5)
    m.aseta_saldo(1, 3)
    viesti = m.tee_tilaus()
    return (viesti, m.varastosaldo(1), m.historian_pituus()), ("Varastossa ei ole tarpeeksi.", 3, 0)


def t14():
    m.nollaa()
    m.lisaa_koriin(1, 2)
    m.lisaa_koriin(3, 2)
    m.aseta_saldo(3, 1)
    viesti = m.tee_tilaus()
    return (
        (viesti, m.varastosaldo(1), m.varastosaldo(3), m.historian_pituus(), m.kori_rivit()),
        ("Varastossa ei ole tarpeeksi.", 20, 1, 0, [(1, 2), (3, 2)]),
    )


TESTIT = [
    (t1, "tuote lisätään koriin ja summa lasketaan"),
    (t2, "sama tuote yhdistyy korissa yhdelle riville"),
    (t3, "liian suuri määrä hylätään"),
    (t4, "tilaus tallentuu historiaan"),
    (t5, "toistetun tilauksen määrän muuttaminen ei muuta vanhaa tilausta"),
    (t6, "toistettu tilaus pienentää varastosaldoa"),
    (t7, "toistettuun tilaukseen lisätty sama tuote yhdistyy riville"),
    (t8, "historia näyttää tilauksen summan tilaushetken hinnalla"),
    (t9, "toistettu tilaus käyttää tuotteiden nykyisiä hintoja"),
    (t10, "alennuskoodi antaa 10 % alennuksen ja summa on pyöristetty senteiksi"),
    (t11, "alennuskoodi ei jää voimaan tilauksen jälkeen"),
    (t12, "historia näyttää tilauksen summan alennuksen kanssa"),
    (t13, "tilausta ei tehdä, jos saldo ei riitä"),
    (t14, "jos yhdenkin rivin saldo ei riitä, mikään saldo ei muutu"),
]


def aja():
    for numero, (testi, selitys) in enumerate(TESTIT, start=1):
        try:
            saatu, odotettu = testi()
        except Exception as e:
            print(f"VIRHE   testi {numero}: {selitys}")
            print(f"        poikkeus: {type(e).__name__}: {e}")
            print("Korjaa virhe ja aja testit uudelleen. Seuraavia testejä ei ajeta ennen kuin tämä menee läpi.")
            return
        if saatu == odotettu:
            print(f"OK      testi {numero}: {selitys}")
        else:
            print(f"VIRHE   testi {numero}: {selitys}")
            print(f"        odotin: {odotettu}")
            print(f"        sain:   {saatu}")
            print("Korjaa virhe ja aja testit uudelleen. Seuraavia testejä ei ajeta ennen kuin tämä menee läpi.")
            return
    print("Kaikki testit menivät läpi.")


if __name__ == "__main__":
    aja()
