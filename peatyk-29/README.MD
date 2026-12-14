# Peatükk 29 · Vastused

1. **Kohalik CA.** Katses loodud CA puudus süsteemi usaldatud juursertifikaatide hulgast. `-CAfile ca.crt` andis kliendile kontrollimiseks vajaliku usaldusjuure.
2. **www.ria.ee.** Ühendus kasutas **TLS 1.3** ja võtmevahetusrühma **`X25519MLKEM768`**. Sertifikaadi kontroll õnnestus.
3. **Lepingu allkiri.** 100-eurose lepinguga õnnestus allkirja kontroll. Pärast summa muutmist 900 euroks kontroll ebaõnnestus, sest faili räsi muutus.

## Käsuväljund

![Kohalik CA, TLS ja muudetud lepingu kontroll](images/terminal.png)

![Windowsi Authenticode'i kontroll ja kohalike juursertifikaatide arv](images/windows.png)
