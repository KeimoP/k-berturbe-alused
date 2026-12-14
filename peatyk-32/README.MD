# Peatükk 32 · Vastused

1. **LWE väikese müraga.** 100 katses taastati kõik 500 bitti. Gaussi meetod leidis õige vektori ilma mürata 100 korral ja müraga 0 korral.
2. **Suurem müra.** 500 bitist taastati 13 valesti, sest vigade summa viis jäägi üle otsustuspiiri. ML-KEM-is arvestatakse parameetrite valikul müra ja pakkimisega, et korrektse kapsli avamise vea tõenäosus jääks väga väikeseks.
3. **Lamport.** Kahe sõnumi SHA-256 räsid erinesid 131 bitis, mistõttu avalikustusid 131 saladuspaari mõlemad pooled. Avalik võti oli 16 384 B ja üks allkiri 8192 B.
4. **Allkirjade võrdlus.** Kõik kolm allkirja läbisid kontrolli. Ajad sisaldavad OpenSSL-i käivitamist. `< 0,01 s` tähistab väljundis kuvatud `0.00 s` mõõtetäpsust.

| Algoritm | Avalik PEM | Allkiri | Mõõdetud aeg |
| --- | ---: | ---: | ---: |
| ML-DSA-65 | 2726 B | 3309 B | < 0,01 s |
| SLH-DSA-SHA2-128s | 122 B | 7856 B | 0,18 s |
| SLH-DSA-SHA2-128f | 122 B | 17 088 B | 0,01 s |

Püsivara jaoks valiksin SLH-DSA-128s, sest allkirjastamine toimub harva ja selle allkiri on 128f omast väiksem. TLS-katses valiksin ML-DSA-65, sest see andis kõige väiksema allkirja ja kiireima allkirjastamise. Seda saab kasutada siis, kui sertifikaadiahel ja kliendid algoritmi toetavad. [NIST FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [NIST FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

## Käsuväljund

![LWE, Lamport ning kolme allkirja võrdlus](images/terminal.png)
