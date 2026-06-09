# NahangX 🐋

> *نهنگ (Nahang)* — Persian for Whale. Silent. Deep. Unstoppable.

**Unauthenticated Active Directory Recon Tool**

```
 ███╗  ██╗ █████╗ ██╗  ██╗  █████╗ ███╗  ██╗  ██████╗  ██╗  ██╗
 ████╗ ██║██╔══██╗██║  ██║ ██╔══██╗████╗ ██║ ██╔════╝  ╚██╗██╔╝
 ██╔██╗██║███████║███████║ ███████║██╔██╗██║ ██║  ███╗   ╚███╔╝
 ██║╚████║██╔══██║██╔══██║ ██╔══██║██║╚████║ ██║   ██║   ██╔██╗
 ██║ ╚███║██║  ██║██║  ██║ ██║  ██║██║ ╚███║ ╚██████╔╝  ██╔╝╚██╗
 ╚═╝  ╚══╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚══╝  ╚═════╝   ╚═╝  ╚═╝
```

---

## What it does

NahangX runs **5 unauthenticated recon modules** against a target AD environment — zero credentials needed.

| Module | Technique | What it finds |
|--------|-----------|---------------|
| DNS | SRV records, zone transfer, hostname resolution | DC names, forest structure |
| Port Scan | TCP connect scan on 16 AD-specific ports | Attack surface |
| LDAP | Anonymous bind, user enum, ADCS discovery | Domain info, users, CAs |
| SMB | Null session, share enumeration | Accessible shares, OS info |
| Kerberos | AS-REQ probing | Valid users, ASREPRoastable accounts |

After running, NahangX prints a **colored summary** with findings and **ready-to-run next-step commands**.

---

## Installation

```bash
git clone https://github.com/EterNullSec/NahangX
cd NahangX
pip install -r requirements.txt
```

---

## Usage

```bash
# Basic scan
python3 nahangx.py -d corp.local -i 192.168.1.10

# With username wordlist
python3 nahangx.py -d corp.local -i 192.168.1.10 -w /usr/share/seclists/Usernames/Names/names.txt

# Skip specific modules
python3 nahangx.py -d corp.local -i 192.168.1.10 --no-smb --no-kerb
```

## Options

```
  -d, --domain     Target domain (required)
  -i, --dc-ip      Domain Controller IP (optional)
  -w, --wordlist   Username wordlist for Kerberos enum
  --no-dns         Skip DNS enumeration
  --no-ldap        Skip LDAP enumeration
  --no-smb         Skip SMB enumeration
  --no-kerb        Skip Kerberos enumeration
  --no-ports       Skip port scan
  -t, --timeout    Connection timeout in seconds (default: 5)
```

---

## Requirements

```
impacket>=0.12.0
ldap3>=2.9.1
dnspython>=2.4.0
colorama>=0.4.6
```

---

## Disclaimer

NahangX is intended for authorized security testing and educational purposes only.
Only use against systems you have explicit permission to test.
The author assumes no liability for misuse.

---

## Author

**Amirhossein Roustaei**
Red Team Operator | Penetration Tester | CRTO | CPTS | CRTP

- GitHub : [@EterNullSec](https://github.com/EterNullSec)
- LinkedIn : [amirhroustaei](https://www.linkedin.com/in/amirhroustaei/)
- Website : [eternull.ink](https://eternull.ink)
