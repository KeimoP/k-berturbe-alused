def vigenere(tekst, voti, suund=1):
    tulemus = []
    i = 0

    for taht in tekst.upper():
        if "A" <= taht <= "Z":
            nihe = ord(voti[i % len(voti)]) - ord("A")
            taht = chr((ord(taht) - ord("A") + suund * nihe) % 26 + ord("A"))
            i += 1
        tulemus.append(taht)

    return "".join(tulemus)


voti = "KOOL"
avatekst = "TULEBHOMMIKUL"
sifr = vigenere(avatekst, voti)
taastatud = vigenere(sifr, voti, -1)

assert taastatud == avatekst
print("Šifritekst:", sifr)
print("Avatekst:", taastatud)
