# Peatükk 31 · Vastused

Lynise hardening index oli **66/100**. Tõenäosus ja mõju on hinnatud skaalal 1–3.

| Leid | NIS2 art 21 lõige 2 | T × M |
| --- | --- | ---: |
| `PKGS-7392`: Lynis leidis haavatavaid pakette | e · nõrkuste käsitlemine | 3 × 3 = 9 |
| `AUTH-9262`: PAM-i paroolitugevuse kontrolli soovitus | i · juurdepääsuhaldus | 2 × 3 = 6 |
| `BOOT-5264`: teenuste tugevdamise soovitus | a · infosüsteemide turve | 2 × 2 = 4 |
| `ACCT-9628`: auditd soovitus | b · intsidentide käsitlemine | 2 × 2 = 4 |
| `FINT-4350`: failide tervikluse seire soovitus | f · turvameetmete tõhususe hindamine | 2 × 2 = 4 |

Suurim risk on vananenud paketid, sest teadaolev nõrkus võib mõjutada süsteemi või andmeid. Riski vähendab paranduste paigaldamine ja kordusaudit. Windowsis olid kõik kolm tulemüüriprofiili sisse lülitatud. Defenderi reaalajakaitse näit oli `False` ning WithSecure oli registreeritud. BitLockeri olek jäi administraatoriõigusteta kontrollimata. [NIS2 artikkel 21](https://eur-lex.europa.eu/eli/dir/2022/2555/oj/est)

## Käsuväljund

![Lynise indeks, viis leidu ja Windowsi tulemüür](images/terminal.png)
