def alennettu_hinta(hinta, ika, jasen):
    if ika < 18 or ika >= 65:
        hinta *= 0.80
    if jasen:
        hinta *= 0.90
    return round(hinta, 2)