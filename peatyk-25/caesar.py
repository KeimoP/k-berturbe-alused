sifr = "WHUH PDDLOP"

for nihe in range(1, 26):
    avatekst = "".join(
        chr((ord(taht) - ord("A") - nihe) % 26 + ord("A"))
        if "A" <= taht <= "Z" else taht
        for taht in sifr
    )
    print(f"{nihe:2}: {avatekst}")
