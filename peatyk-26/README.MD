# Peatükk 26 · Vastused

1. **ECB ja CBC.** ECB andis 4 ühesugust 16-baidist šifritekstiplokki. CBC andis 4 erinevat plokki ja ükski rida ei kordunud.
2. **AES-GCM.** Algne sõnum dekrüpteerus. Ühe biti muutmisel tagastas kontroll `InvalidTag` ja muudetud sõnumit ei väljastatud.
3. **Täidis.** CBC koos PKCS#7 täidisega lisab juba täpselt 16-baidisele sisendile terve 16-baidise täidiseploki. Šifriteksti pikkuseks sai 32 baiti.
4. **BitLocker.** C: krüpteerimismeetod ja võtmekaitsjate tüübid jäid tuvastamata. Windows keelas päringu administraatoriõiguste puudumise tõttu.

## Käsuväljund

![AES-CBC, vale parool ning ECB ja CBC plokid](images/cbc-ecb.png)

![AES-GCM ja CBC täidise pikkused](images/gcm-taidis.png)

![BitLockeri päringu väljund](images/bitlocker.png)
