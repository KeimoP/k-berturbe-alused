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

- **Windows:** 22 eri TCP-porti (38 kuulavat soklit).
- **WSL Ubuntu:** 1 TCP-port, DNS 53 (3 soklit). Nmap leidis aadressil `127.0.0.1` 0 avatud porti. DNS kuulas teistel kohalikel aadressidel.
- **Intel LMS** (`664`, `16993`): kui Intel AMT haldust pole vaja, saab teenuse administraatorina peatada käsuga `Stop-Service LMS` ja automaatkäivituse keelata käsuga `Set-Service LMS -StartupType Disabled`.
- `127.0.0.1` ja `::1` on kohalikud. `0.0.0.0` ja `::` tähendavad kuulamist kõigil vastava protokolli liidestel. Tegelik ligipääs sõltub ka tulemüürist.

![Windowsi ja WSL-i käsuväljund](images/pordid.png)

## SPF ja DMARC

```bash
dig +short TXT ria.ee | grep spf
dig +short TXT _dmarc.ria.ee
dig +short TXT _dmarc.hkhk.edu.ee
```

**ria.ee:** SPF `-all`, DMARC `p=reject`. **hkhk.edu.ee:** `p=quarantine` palub vastuvõtjal DMARC-kontrollis läbi kukkunud kirja karantiini panna.

## SQLite

```bash
python3 peatyk-24/sqlsyst.py
```

Parameeter `?` käsitleb sisendit tervikuna tekstina. `O'Neil` leiti, puuduva nime päring andis `[]`.

![DNS-i ja SQLite'i käsuväljund](images/dns-sqlite.png)
