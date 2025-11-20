import subprocess
import os
import re

def scan_vulns(domain, recon_path):
    print("[+] Ξεκινάω vulnerability scanning...")
    alive_file = f"{recon_path}/alive.txt"
    
    if not os.path.exists(alive_file):
        print("[!] Δεν βρέθηκε alive.txt – τρέξε recon πρώτα")
        return

    # 1. Log4Shell scanner
    print("   [+] Ψάχνω για Log4Shell (CVE-2021-44228)...")
    log4shell = subprocess.getoutput(f'gf log4shell {alive_file} || true')
    if log4shell:
        print("\033[91m[!] ΒΡΕΘΗΚΕ Log4Shell!\033[0m")
        with open(f"{recon_path}/log4shell.txt", "w") as f:
            f.write(log4shell)

    # 2. Nuclei με custom templates (τα πιο γρήγορα + επικίνδυνα)
    print("   [+] Τρέχω Nuclei (critical + high)...")
    subprocess.run(f"nuclei -l {alive_file} -t cves/ -severity critical,high -silent -o {recon_path}/nuclei_critical.txt", shell=True)

    # 3. Open redirects → XSS test
    print("   [+] Ψάχνω open redirects...")
    subprocess.run(f"cat {alive_file} | gf redirect | qsreplace 'http://evil.com' | httpx -silent -store-response-dir {recon_path}/redirects -title | tee {recon_path}/open_redirects.txt", shell=True)

    print(f"[+] Scan τελείωσε! Κοίτα:")
    print(f"    → {recon_path}/nuclei_critical.txt")
    print(f"    → {recon_path}/log4shell.txt (αν υπάρχει)")
    print(f"    → {recon_path}/open_redirects.txt")
