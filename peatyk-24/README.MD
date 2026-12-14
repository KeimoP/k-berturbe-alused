# Peatükk 24 · Praktiline ülesanne

## Kuulavad pordid

```powershell
$ports = Get-NetTCPConnection -State Listen
($ports.LocalPort | Sort-Object -Unique).Count
$ports.Count
Get-Process LMS | ForEach-Object { $ports | Where-Object OwningProcess -EQ $_.Id }
```

```bash
ss -tulpn
ss -H -ltn
nmap -sV localhost
```

Aadressid `127.0.0.1` ja `::1` on kohalikud. `0.0.0.0` ja `::` tähendavad kuulamist kõigil vastava protokolli liidestel.

![Windowsi ja WSL-i käsuväljund](images/pordid.png)

## SPF ja DMARC

```bash
dig +short TXT ria.ee | grep spf
dig +short TXT _dmarc.ria.ee
dig +short TXT _dmarc.hkhk.edu.ee
```

**ria.ee:** SPF `-all`, DMARC `p=reject`.

## SQLite

```bash
python3 peatyk-24/sqlsyst.py
```

![DNS-i ja SQLite'i käsuväljund](images/dns-sqlite.png)

## Vastused

1. **Mitu porti kuulas?** Windowsis 22 eri TCP-porti (38 soklit). WSL-is 1 TCP-port, DNS 53 (3 soklit). Nmap leidis aadressil `127.0.0.1` 0 avatud porti, sest DNS kuulas teistel kohalikel aadressidel.
2. **Millise teenuse saab sulgeda?** Kui arvutil Intel AMT haldust ei kasutata, saab Intel LMS-i (TCP 664 ja 16993) administraatorina peatada käsuga `Stop-Service LMS` ja automaatkäivituse keelata käsuga `Set-Service LMS -StartupType Disabled`.
3. **Mis on kooli DMARC-poliitika?** `hkhk.edu.ee` kasutab `p=quarantine`. See palub vastuvõtjal panna DMARC-kontrollis läbi kukkunud kirjad karantiini, näiteks rämpsposti.
4. **Miks andis parameetriga päring `[]`?** SQLite käsitles kogu sisendit tekstiväärtusena. Ühegi rea nimi ei vastanud sellele väärtusele, seega oli tulemus tühi.
