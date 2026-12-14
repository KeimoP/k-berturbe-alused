# Peatükk 30 · Vastused

1. **ML-KEM-768.** Avalik PEM-fail oli 1686 B ja kapsel 1088 B. Peatüki 28 X25519 avalik PEM-fail oli 113 B. X25519 vahetab avalikke võtmeid ning sellel puudub eraldi KEM-kapsel. Kapseldatud ja avatud saladused ühtisid.
2. **Allkiri.** ML-DSA-65 allkiri oli 3309 B ja Ed25519 allkiri 64 B, seega oli ML-DSA-65 allkiri umbes **51,7 korda** suurem.
3. **Võtmevahetus.** `curl` kasutas Google’iga TLS 1.3 hübriidrühma `X25519MLKEM768`. Brauseri tulemus jäi kontrollimata.

## Käsuväljund

![ML-KEM, ML-DSA, Ed25519 ja Google’i TLS-i kätlus](images/terminal.png)
