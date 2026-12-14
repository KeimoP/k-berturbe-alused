# Peatükk 28 · Vastused

1. **Jagatud saladus.** Väikese Diffie–Hellmani näites said mõlemad tulemuseks `2`. X25519 mõlema poole 32-baidised saladused olid samuti võrdsed.
2. **Avalike võtmete suurus.** RSA-3072 avalik PEM-fail oli 625 B ja X25519 oma 113 B. RSA fail oli umbes 5,5 korda suurem.
3. **SSH-võti.** `id_ed25519.pub` on jagamiseks mõeldud avalik võti. `id_ed25519` on privaatvõti, millega saab kasutaja nimel autentida.
4. **Allkirja kontroll.** Algne fail läbis kontrolli. Pärast teksti muutmist kontroll ebaõnnestus, sest allkiri seostub algse sõnumiga.

## Käsuväljund

![Diffie–Hellman, X25519, RSA, SSH ja Ed25519](images/terminal.png)
