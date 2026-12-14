# Peatükk 27 · Vastused

1. **Laviiniefekt.** `tere` ja `Tere` SHA-256 räsid erinesid 140 bitis 256-st.
2. **Sool.** `mkpasswd` kasutas igal käivitamisel uut juhuslikku soola, mistõttu sama parool andis eri räsid. Katsetasin SHA-512-crypti ja yescrypti näidisparooliga.
3. **John.** Sõnastikukatset ei käivitatud. Juhuslik parool jääb leidmata, kui see puudub kasutatavast sõnastikust.
4. **HMAC.** Sama sõnum andis erineva võtmega erineva HMAC-i. Vastuvõtja saab õige võtmega arvutatud HMAC-i võrreldes sõnumi terviklust ja päritolu kontrollida.
5. **Kiirus.** Scrypt tegi umbes 17,79 katset sekundis ja oli 245305 korda aeglasem kui SHA-256. Kõigi `26^8 = 208 827 064 576` variandi läbimiseks kuluks mõõdetud ühe lõime kiirusel umbes 372,0 aastat.

## Käsuväljund

![SHA-256, sool, HMAC, scrypt ja Windowsi failiräsi](images/terminal.png)
