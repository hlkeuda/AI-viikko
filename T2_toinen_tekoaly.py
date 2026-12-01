# Tämän funktion on tehnyt toinen tekoäly.
# Se näyttää toimivan. Mutta onko se oikein? Testaa se omilla testeilläsi.

def alennettu_hinta(hinta, ika, jasen):
    alennus = 0
    if ika <= 18 or ika >= 65:
        alennus = alennus + 20
    if jasen:
        alennus = alennus + 10
    return round(hinta * (100 - alennus) / 100, 2)
