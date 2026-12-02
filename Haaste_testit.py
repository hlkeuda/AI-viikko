# Testit ohjelmalle Haaste_tilaukset.py.
# Aja: python Haaste_testit.py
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
