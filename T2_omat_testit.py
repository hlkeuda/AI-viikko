# Tähän kirjoitat omat testisi.
# Aja tämä tiedosto: python T2_omat_testit.py
import importlib

# Tässä kerrotaan, minkä tiedoston funktiota testataan.
# Vaiheissa 2 ja 3 testataan chatin tekemää tiedostoa alennus.py: "alennus".
# Vaiheessa 4 vaihdat sanan toiseen: "T2_toinen_tekoaly".
TESTATTAVA = "alennus"


alennettu_hinta = importlib.import_module(TESTATTAVA).alennettu_hinta


def tarkista(hinta, ika, jasen, odotettu, selitys):
    """Yksi testi: funktion tulos pitää olla sama kuin odotettu tulos."""
    try:
        saatu = alennettu_hinta(hinta, ika, jasen)
    except Exception as e:
        saatu = "virhe: " + str(e)
    if saatu == odotettu:
        print("OK     ", selitys)
    else:
        print("VIRHE  ", selitys, "| odotin", odotettu, "| sain", saatu)


def tarkista_virhe(hinta, ika, jasen, selitys):
    """Yksi testi: funktion pitää antaa ValueError-virhe."""
    try:
        alennettu_hinta(hinta, ika, jasen)
        print("VIRHE  ", selitys, "| funktion olisi pitänyt antaa ValueError")
    except ValueError:
        print("OK     ", selitys)
    except Exception as e:
        print("VIRHE  ", selitys, "| väärä virhe:", type(e).__name__)


# Yksi testi on yksi rivi:
# tarkista(hinta, ikä, jäsen, oikea tulos, "lyhyt selitys")
# True = on jäsen, False = ei ole jäsen. Desimaalierotin on piste (19.99).

# Valmis testi 1: tavallinen asiakas ei saa alennusta
tarkista(100, 30, False, 100.00, "tavallinen asiakas")

# Valmis testi 2: jäsen saa 10 % alennuksen, 100 euroa -> 90 euroa
tarkista(100, 30, True, 90.00, "jäsen")

# Valmis testi 3 (VAIHE 3): poista rivin alusta risuaita #, kun saat oikeat säännöt.
# tarkista_virhe(-5, 30, False, "negatiivinen hinta")

# Kirjoita omat testisi tähän alle. Kopioi esimerkkirivi ja vaihda luvut.
