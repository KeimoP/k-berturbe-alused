# Peatükk 25 · Vastused

1. **Caesari šiffer.** Nihe `3` andis avateksti `TERE MAAILM`.
2. **Tähesagedus.** Failis [tekst.txt](tekst.txt) olid sagedasimad tähed **a** (190), **e** (123), **t** (101), **i** (89) ja **s** (85).
3. **Võtme korduskasutus.** Sama võtme kaks koopiat tühistavad teineteist, sest `k XOR k = 0`. Seetõttu `c1 XOR c2 = p1 XOR p2`. Kui ründaja teab ühe sõnumi avateksti, saab ta samadel positsioonidel teise sõnumi avateksti taastada.
4. **Base64.** Algse parooli saab Base64-st ilma võtmeta taastada. Näiteks `a2Fzc2kxMjM=` dekodeerub kujule `kassi123`.

## Käsuväljund

![Caesari šiffer, ROT13 ja kõik 25 nihet](images/caesar.png)

![Tähesagedus, Vigenère, XOR, Base64 ja juhuslikud baidid](images/katsed.png)
