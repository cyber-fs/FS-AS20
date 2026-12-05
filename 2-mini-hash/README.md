## Password Policy & Hashinfo
* **Hashalgoritm:** MD5 (`-m 0`)
* **Antal hashar:** 10 st (sparade i `my_passwords.txt`, en hash per rad)
* **Lösenordslängd:** 11 tecken
* **Teckenuppsättning:** Endast siffror (`0–9`), motsvarar masken `?d` × 11 (`?d?d?d?d?d?d?d?d?d?d?d`)
* **Nyckelutrymme:** $10^{11}$ (100 miljarder kombinationer)

## Så här knäcker du hasharna
Kör skriptet `crack-hash.sh` med masken för 11 siffror:

```bash
./crack-hash.sh my_passwords.txt ?d?d?d?d?d?d?d?d?d?d?d
```

---

## Pwned by Alex
All 10 password hashes cracked! Try harder next time.

![Pwned](pwned.png)
