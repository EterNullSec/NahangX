#!/usr/bin/env python3
"""
NahangX - Unauthenticated Active Directory Recon Tool
Author : Amirhossein Roustaei (@EterNullSec)
GitHub : https://github.com/EterNullSec/NahangX
"""

import argparse
import socket
import struct
import os
from datetime import datetime

try:
    import dns.resolver, dns.query, dns.zone
    HAS_DNS = True
except ImportError:
    HAS_DNS = False

try:
    import ldap3
    HAS_LDAP = True
except ImportError:
    HAS_LDAP = False

try:
    from impacket.smbconnection import SMBConnection
    HAS_IMPACKET = True
except ImportError:
    HAS_IMPACKET = False

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    HAS_COLOR = True
except ImportError:
    HAS_COLOR = False

RED  = '\033[1;91m'
BLUE = '\033[1;94m'
GRAY = '\033[0;90m'
NC   = '\033[0m'

def c(text, color):
    if not HAS_COLOR: return text
    m = {'red': Fore.RED,'green': Fore.GREEN,'yellow': Fore.YELLOW,
         'cyan': Fore.CYAN,'blue': Fore.BLUE,'white': Fore.WHITE,
         'bold': Style.BRIGHT,'dim': Style.DIM}
    return f"{m.get(color,'')}{text}{Style.RESET_ALL}"

def banner():
    print(f"{RED} \u2588\u2588\u2588\u2557  \u2588\u2588\u2557 \u2588\u2588\u2588\u2588\u2588\u2557\u2588\u2588\u2557  \u2588\u2588\u2557  \u2588\u2588\u2588\u2588\u2588\u2557 \u2588\u2588\u2588\u2557  \u2588\u2588\u2557  \u2588\u2588\u2588\u2588\u2588\u2588\u2557  {BLUE}\u2588\u2588\u2557  \u2588\u2588\u2557{NC}")
    print(f"{RED} \u2588\u2588\u2588\u2588\u2557 \u2588\u2588\u2551\u2588\u2588\u2554\u2550\u2550\u2588\u2588\u2557\u2588\u2588\u2551  \u2588\u2588\u2551 \u2588\u2588\u2554\u2550\u2550\u2588\u2588\u2557\u2588\u2588\u2588\u2588\u2557 \u2588\u2588\u2551 \u2588\u2588\u2554\u2550\u2550\u2550\u2550\u255d  {BLUE}\u255a\u2588\u2588\u2557\u2588\u2588\u2554\u255d{NC}")
    print(f"{RED} \u2588\u2588\u2554\u2588\u2588\u2557\u2588\u2588\u2551\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2551\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2551 \u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2551\u2588\u2588\u2554\u2588\u2588\u2557\u2588\u2588\u2551 \u2588\u2588\u2551  \u2588\u2588\u2588\u2557   {BLUE}\u255a\u2588\u2588\u2588\u2554\u255d {NC}")
    print(f"{RED} \u2588\u2588\u2551\u255a\u2588\u2588\u2588\u2588\u2551\u2588\u2588\u2554\u2550\u2550\u2588\u2588\u2551\u2588\u2588\u2554\u2550\u2550\u2588\u2588\u2551 \u2588\u2588\u2554\u2550\u2550\u2588\u2588\u2551\u2588\u2588\u2551\u255a\u2588\u2588\u2588\u2588\u2551 \u2588\u2588\u2551   \u2588\u2588\u2551   {BLUE}\u2588\u2588\u2554\u2588\u2588\u2557 {NC}")
    print(f"{RED} \u2588\u2588\u2551 \u255a\u2588\u2588\u2588\u2551\u2588\u2588\u2551  \u2588\u2588\u2551\u2588\u2588\u2551  \u2588\u2588\u2551 \u2588\u2588\u2551  \u2588\u2588\u2551\u2588\u2588\u2551 \u255a\u2588\u2588\u2588\u2551 \u255a\u2588\u2588\u2588\u2588\u2588\u2588\u2554\u255d  {BLUE}\u2588\u2588\u2554\u255d\u255a\u2588\u2588\u2557{NC}")
    print(f"{RED} \u255a\u2550\u255d  \u255a\u2550\u2550\u255d\u255a\u2550\u255d  \u255a\u2550\u255d\u255a\u2550\u255d  \u255a\u2550\u255d \u255a\u2550\u255d  \u255a\u2550\u255d\u255a\u2550\u255d  \u255a\u2550\u2550\u255d  \u255a\u2550\u2550\u2550\u2550\u2550\u255d   {BLUE}\u255a\u2550\u255d  \u255a\u2550\u255d{NC}")
    print(f"\n    {GRAY}\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501{NC}")
    print(f"      {RED}NAHANG{NC}{BLUE}X{NC}  {GRAY}Unauthenticated Active Directory Recon  \u0646\u0647\u0646\u06af{NC}")
    print(f"      {GRAY}Author : {NC}{RED}Amirhossein Roustaei{NC}  {GRAY}(@EterNullSec){NC}")
    print(f"      {GRAY}GitHub : {NC}{BLUE}github.com/EterNullSec/NahangX{NC}")
    print(f"    {GRAY}\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501{NC}\n")

def section(title):
    print(f"\n{c('─'*60,'dim')}")
    print(c(f"  ► {title}", 'yellow'))
    print(c('─'*60,'dim'))

def found(label, value):
    print(f"  {c('[+]','green')} {c(label+':','white')} {c(str(value),'cyan')}")

def info(msg):
    print(f"  {c('[*]','cyan')} {msg}")

def warn(msg):
    print(f"  {c('[-]','yellow')} {msg}")

def suggest(msg):
    print(f"  {c('[→]','green')} {c(msg,'green')}")

def enum_dns(domain, dc_ip):
    section("DNS Enumeration")
    results = {}
    if not HAS_DNS:
        warn("dnspython not installed — skipping"); return results

    resolver = dns.resolver.Resolver()
    if dc_ip: resolver.nameservers = [dc_ip]

    for rec in [f"_ldap._tcp.{domain}", f"_ldap._tcp.dc._msdcs.{domain}",
                f"_kerberos._tcp.{domain}", f"_gc._tcp.{domain}"]:
        try:
            for rdata in resolver.resolve(rec, 'SRV'):
                found(rec, f"{rdata.target}:{rdata.port}")
                results.setdefault('srv_records',[]).append(f"{rdata.target}:{rdata.port}")
        except Exception: pass

    if 'srv_records' not in results: warn("No SRV records found")

    info("Attempting zone transfer...")
    try:
        for ns in resolver.resolve(domain, 'NS'):
            try:
                zone  = dns.zone.from_xfr(dns.query.xfr(str(ns.target), domain, timeout=3))
                names = list(zone.nodes.keys())
                found("Zone Transfer SUCCESS", f"{len(names)} records")
                results['zone_transfer'] = True
                suggest(f"dig axfr @{ns.target} {domain}")
            except Exception: pass
    except Exception: pass

    if 'zone_transfer' not in results: warn("Zone transfer not allowed (expected)")

    info("Resolving common AD hostnames...")
    for host in ['dc','dc01','dc1','ldap','gc','fs','mail','exchange','adfs']:
        fqdn = f"{host}.{domain}"
        try:
            ip = str(resolver.resolve(fqdn,'A')[0])
            found(fqdn, ip)
            results.setdefault('resolved_hosts',[]).append({'host':fqdn,'ip':ip})
        except Exception: pass

    if 'resolved_hosts' not in results: warn("No common AD hostnames resolved")
    return results

def enum_ports(domain, dc_ip):
    section("Port Scan — AD Services")
    target = dc_ip if dc_ip else domain
    ports  = {53:"DNS",88:"Kerberos",135:"MSRPC",139:"NetBIOS",389:"LDAP",
              445:"SMB",636:"LDAPS",3268:"GC LDAP",3269:"GC LDAPS",
              3389:"RDP",5985:"WinRM",5986:"WinRM SSL",9389:"AD Web Services"}
    open_ports = []
    info(f"Scanning {len(ports)} AD ports on {target}...")
    for port, service in ports.items():
        try:
            s = socket.socket(); s.settimeout(1)
            if s.connect_ex((target, port)) == 0:
                open_ports.append(port)
                found(f"Port {port}", f"OPEN — {service}")
                if port == 3389: suggest(f"xfreerdp /u:administrator /p:'' /v:{target}")
                if port == 5985: suggest(f"evil-winrm -i {target} -u administrator -p ''")
            s.close()
        except Exception: pass
    if not open_ports: warn("No open ports found")
    return {'open_ports': open_ports}

def enum_ldap(domain, dc_ip):
    section("LDAP Null Bind Enumeration")
    results = {}
    if not HAS_LDAP:
        warn("ldap3 not installed — skipping"); return results

    target  = dc_ip if dc_ip else domain
    base_dn = ','.join([f"DC={p}" for p in domain.split('.')])

    for port, ssl in [(389,False),(636,True)]:
        try:
            srv  = ldap3.Server(target, port=port, use_ssl=ssl, get_info=ldap3.ALL, connect_timeout=5)
            conn = ldap3.Connection(srv, authentication=ldap3.ANONYMOUS, receive_timeout=5)
            if not conn.bind():
                warn(f"Anonymous bind failed on port {port}"); continue

            found("Anonymous Bind", f"SUCCESS port {port}")
            results['anonymous_bind'] = True

            if srv.info and hasattr(srv.info,'other') and srv.info.other:
                levels = {'0':'Win2000','2':'Win2003','3':'Win2008','4':'Win2008R2',
                          '5':'Win2012','6':'Win2012R2','7':'Win2016+'}
                for key in ['forestFunctionality','domainFunctionality']:
                    val = srv.info.other.get(key)
                    if val:
                        found(key.replace('Functionality',' Level'),
                              levels.get(str(val[0]),str(val[0])))

            if srv.info and srv.info.naming_contexts:
                for nc in srv.info.naming_contexts:
                    found("Naming Context", str(nc))

            try:
                conn.search(base_dn,'(&(objectClass=user)(objectCategory=person))',
                            ldap3.SUBTREE,attributes=['sAMAccountName'],size_limit=50)
                if conn.entries:
                    users = [str(e.sAMAccountName) for e in conn.entries if e.sAMAccountName]
                    found("Users Enumerated", f"{len(users)} (no creds)")
                    results['users'] = users
                    for u in users[:10]: found("  User", u)
                    if len(users)>10: info(f"  ... and {len(users)-10} more")
                    suggest(f"ldapsearch -x -H ldap://{target} -b '{base_dn}' '(objectClass=user)' sAMAccountName")
            except Exception: pass

            try:
                conn.search(f"CN=Configuration,{base_dn}",'(objectClass=pKIEnrollmentService)',
                            ldap3.SUBTREE,attributes=['cn','dNSHostName'])
                if conn.entries:
                    for e in conn.entries:
                        found("ADCS CA Found", str(e.cn))
                        if e.dNSHostName: found("  CA Host", str(e.dNSHostName))
                    results['adcs'] = True
                    suggest(f"certipy find -u user@{domain} -p pass -dc-ip {target} -vulnerable")
            except Exception: pass

            conn.unbind(); break
        except Exception as e:
            warn(f"LDAP port {port}: {str(e)[:50]}")

    if 'anonymous_bind' not in results:
        warn("LDAP anonymous bind not allowed")
    return results

def enum_smb(domain, dc_ip):
    section("SMB Null Session Enumeration")
    results = {}
    if not HAS_IMPACKET:
        warn("impacket not installed — skipping"); return results

    target = dc_ip if dc_ip else domain
    try:
        smb = SMBConnection(target, target, timeout=5)
        smb.login('', '')
        found("SMB Null Session", "SUCCESS")
        results['null_session'] = True
        for fn, lbl in [(smb.getServerOS,'OS'),(smb.getServerName,'Server'),
                        (smb.getServerDomain,'Domain')]:
            try:
                v = fn()
                if v: found(lbl, v)
            except Exception: pass
        try:
            shares = smb.listShares()
            found("Shares Found", len(shares))
            readable = []
            for sh in shares:
                name = sh['shi1_netname'][:-1]
                found("  Share", name)
                try:
                    smb.listPath(name,'*')
                    readable.append(name)
                    found("  Readable", f"{name} — anonymous access!")
                    suggest(f"smbclient //{target}/{name} -N")
                except Exception: pass
            if readable: results['readable_shares'] = readable
        except Exception as e:
            warn(f"Share enum failed: {str(e)[:50]}")
        smb.logoff()
    except Exception as e:
        err = str(e)
        if 'ACCESS_DENIED' in err or 'LOGON_FAILURE' in err:
            warn(f"SMB null session denied")
        else:
            warn(f"SMB failed: {err[:80]}")
        results['null_session'] = False
    return results

def enum_kerberos(domain, dc_ip, wordlist=None):
    section("Kerberos Pre-Auth Enumeration")
    results = {}
    target  = dc_ip if dc_ip else domain

    try:
        s = socket.socket(); s.settimeout(5)
        if s.connect_ex((target,88)) != 0:
            warn("Kerberos port 88 closed"); return results
        s.close()
        found("Kerberos Port 88", "OPEN")
    except Exception:
        warn("Cannot reach Kerberos port 88"); return results

    default_users = ['administrator','admin','guest','krbtgt','svc_sql',
                     'svc_backup','svc_admin','helpdesk','support','service',
                     'backup','sqlservice','webservice','it','operator']

    if wordlist:
        try:
            with open(wordlist) as f:
                users = [l.strip() for l in f if l.strip()]
            info(f"Loaded {len(users)} usernames from wordlist")
        except Exception:
            warn(f"Could not load {wordlist}"); users = default_users
    else:
        users = default_users
        info(f"Testing {len(users)} common usernames (use -w for wordlist)")

    valid, asrep = [], []
    for username in users:
        try:
            r = _kerb_check(target, domain, username)
            if r == 'VALID':
                valid.append(username); found("Valid User", username)
            elif r == 'ASREP':
                valid.append(username); asrep.append(username)
                found("ASREPRoastable", f"{username} ← NO PRE-AUTH!")
                suggest(f"impacket-GetNPUsers {domain}/{username} -no-pass "
                        f"-dc-ip {target} -format hashcat")
        except Exception: pass

    if valid:
        found("Valid Users Total", len(valid)); results['valid_users'] = valid
    else:
        warn("No valid users found")
    if asrep:
        found("ASREPRoastable Total", len(asrep)); results['asrep_users'] = asrep
    return results

def _kerb_check(dc, domain, user):
    try:
        req = _asreq(domain.upper().encode(), user.encode())
        s   = socket.socket(); s.settimeout(3)
        s.connect((dc,88))
        s.sendall(struct.pack('>I',len(req))+req)
        raw = s.recv(4)
        if len(raw)<4: s.close(); return 'UNKNOWN'
        n    = struct.unpack('>I',raw)[0]
        resp = b''
        while len(resp)<n:
            chunk = s.recv(4096)
            if not chunk: break
            resp += chunk
        s.close()
        if not resp: return 'UNKNOWN'
        if resp[0:1]==b'\x6b': return 'ASREP'
        if resp[0:1]==b'\x7e':
            return 'INVALID' if b'\x02\x01\x06' in resp else 'VALID'
        return 'UNKNOWN'
    except Exception: return 'UNKNOWN'

def _asreq(realm, cname):
    nonce = struct.unpack('>I',os.urandom(4))[0]
    def L(n):
        if n<0x80: return bytes([n])
        if n<0x100: return b'\x81'+bytes([n])
        return b'\x82'+struct.pack('>H',n)
    def T(t,b): return bytes([t])+L(len(b))+b
    def S(*i):
        b=b''.join(i); return b'\x30'+L(len(b))+b
    def I(n):
        e=n.to_bytes((n.bit_length()+7)//8 or 1,'big')
        if e[0]&0x80: e=b'\x00'+e
        return b'\x02'+bytes([len(e)])+e
    def G(s):
        if isinstance(s,bytes): s=s.decode()
        return b'\x1b'+bytes([len(s)])+s.encode()
    def B(b): return b'\x03'+bytes([len(b)+1])+b'\x00'+b
    r=realm.decode() if isinstance(realm,bytes) else realm
    u=cname.decode() if isinstance(cname,bytes) else cname
    body=S(T(0xa0,B(b'\x50\x00\x00\x00')),
           T(0xa1,S(T(0xa0,I(1)),T(0xa1,S(G(u))))),
           T(0xa2,G(r)),
           T(0xa3,S(T(0xa0,I(2)),T(0xa1,S(G('krbtgt'),G(r))))),
           T(0xa5,b'\x18\x0f'+b'20370913024805Z'),
           T(0xa7,I(nonce)),
           T(0xa8,S(I(18),I(17),I(23))))
    inner=S(T(0xa1,I(5)),T(0xa2,I(10)),T(0xa4,body))
    return T(0x6a,inner[2:])

def print_summary(domain, dc_ip, dns_r, ldap_r, smb_r, kerb_r, port_r):
    print(f"\n    {GRAY}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{NC}")
    print(f"      {RED}NAHANG{NC}{BLUE}X{NC}  {GRAY}SCAN COMPLETE{NC}")
    print(f"    {GRAY}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{NC}\n")
    print(f"  {c('Target:','white')} {c(domain,'cyan')}   {c('DC:','white')} {c(dc_ip or 'auto','cyan')}")
    print(f"  {c('Time:','white')}   {c(datetime.now().strftime('%Y-%m-%d %H:%M:%S'),'dim')}\n")

    findings = []
    if dns_r.get('zone_transfer'):      findings.append(c("  [CRITICAL]  DNS Zone Transfer allowed!","red"))
    if ldap_r.get('anonymous_bind'):    findings.append(c("  [HIGH]      LDAP Anonymous Bind allowed","yellow"))
    if ldap_r.get('users'):             findings.append(c(f"  [HIGH]      {len(ldap_r['users'])} users enumerated (no creds)","yellow"))
    if ldap_r.get('adcs'):              findings.append(c("  [HIGH]      ADCS CA found — check ESC1-ESC8","yellow"))
    if smb_r.get('null_session'):       findings.append(c("  [HIGH]      SMB Null Session allowed","yellow"))
    if smb_r.get('readable_shares'):    findings.append(c(f"  [HIGH]      Readable shares: {', '.join(smb_r['readable_shares'])}","yellow"))
    if kerb_r.get('asrep_users'):       findings.append(c(f"  [HIGH]      {len(kerb_r['asrep_users'])} ASREPRoastable users","yellow"))
    if kerb_r.get('valid_users'):       findings.append(c(f"  [MEDIUM]    {len(kerb_r['valid_users'])} valid usernames confirmed","cyan"))
    if 3389 in port_r.get('open_ports',[]): findings.append(c("  [INFO]      RDP open","dim"))
    if 5985 in port_r.get('open_ports',[]): findings.append(c("  [INFO]      WinRM open","dim"))

    if findings:
        print(c("  FINDINGS:",'bold'))
        for f in findings: print(f)
    else:
        print(c("  No critical findings — target appears well hardened",'green'))

    print(f"\n{c('  NEXT STEPS:','bold')}")
    steps = []
    if kerb_r.get('valid_users'):
        steps.append(f"  → Password spray : kerbrute passwordspray --dc {dc_ip or domain} --domain {domain} users.txt 'Password123'")
    for u in kerb_r.get('asrep_users',[]):
        steps.append(f"  → ASREPRoast     : impacket-GetNPUsers {domain}/{u} -no-pass -dc-ip {dc_ip or domain} -format hashcat")
    if ldap_r.get('anonymous_bind'):
        steps.append(f"  → LDAP dump      : ldapdomaindump -u '' -p '' {dc_ip or domain}")
    if smb_r.get('null_session'):
        steps.append(f"  → RID brute      : impacket-lookupsid {domain}/guest@{dc_ip or domain} -no-pass")
    if ldap_r.get('adcs'):
        steps.append(f"  → ADCS enum      : certipy find -u user@{domain} -p pass -dc-ip {dc_ip or domain} -vulnerable")
    if not steps:
        steps.append("  → Try credential stuffing with common passwords")
        steps.append("  → Run with -w to test more usernames via Kerberos")
    for s in steps: print(c(s,'green'))

    print(f"\n    {GRAY}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{NC}")
    print(f"      {GRAY}github.com/EterNullSec/NahangX  ·  for authorized testing only{NC}\n")

def main():
    parser = argparse.ArgumentParser(
        description='NahangX — Unauthenticated Active Directory Recon',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 nahangx.py -d corp.local -i 192.168.1.10
  python3 nahangx.py -d corp.local -i 192.168.1.10 -w /usr/share/seclists/Usernames/Names/names.txt
  python3 nahangx.py -d corp.local --no-smb --no-kerb
        """
    )
    parser.add_argument('-d','--domain',  required=True, help='Target domain (e.g. corp.local)')
    parser.add_argument('-i','--dc-ip',   default=None,  help='Domain Controller IP (optional)')
    parser.add_argument('-w','--wordlist',default=None,  help='Username wordlist for Kerberos enum')
    parser.add_argument('--no-dns',  action='store_true', help='Skip DNS')
    parser.add_argument('--no-ldap', action='store_true', help='Skip LDAP')
    parser.add_argument('--no-smb',  action='store_true', help='Skip SMB')
    parser.add_argument('--no-kerb', action='store_true', help='Skip Kerberos')
    parser.add_argument('--no-ports',action='store_true', help='Skip port scan')
    parser.add_argument('-t','--timeout',default=5,type=int,help='Timeout seconds (default: 5)')
    args = parser.parse_args()

    banner()
    print(c(f"  [*] Target : {args.domain}",'cyan'))
    print(c(f"  [*] DC IP  : {args.dc_ip or 'auto-detect'}",'cyan'))
    print(c(f"  [*] Time   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",'cyan'))

    dns_r  = enum_dns(args.domain,args.dc_ip)    if not args.no_dns   else {}
    port_r = enum_ports(args.domain,args.dc_ip)  if not args.no_ports else {}
    ldap_r = enum_ldap(args.domain,args.dc_ip)   if not args.no_ldap  else {}
    smb_r  = enum_smb(args.domain,args.dc_ip)    if not args.no_smb   else {}
    kerb_r = enum_kerberos(args.domain,args.dc_ip,args.wordlist) if not args.no_kerb else {}

    print_summary(args.domain,args.dc_ip,dns_r,ldap_r,smb_r,kerb_r,port_r)

if __name__ == '__main__':
    main()
