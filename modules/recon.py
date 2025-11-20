import subprocess
import os
from concurrent.futures import ThreadPoolExecutor
import time

def run_command(cmd, output_file=None):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)
        if output_file:
            with open(output_file, "w") as f:
                f.write(result.stdout)
        return result.stdout
    except Exception as e:
        return f"[!] Error: {e}"

def subdomain_enum(domain):
    print("[+] Ξεκινάω subdomain enumeration...")
    os.makedirs("results", exist_ok=True)
    os.makedirs(f"results/{domain}", exist_ok=True)

    # 1. Amass enum + intel
    print("   [+] Amass passive + active...")
    run_command(f"amass enum -passive -d {domain} -o results/{domain}/amass_passive.txt")
    run_command(f"amass enum -active -brute -d {domain} -o results/{domain}/amass_active.txt")

    # 2. Subfinder
    print("   [+] Subfinder...")
    run_command(f"subfinder -d {domain} -all -o results/{domain}/subfinder.txt")

    # 3. Συνδυάζουμε όλα τα subdomains
    run_command(f"cat results/{domain}/*.txt 2>/dev/null | sort -u > results/{domain}/all_subdomains.txt")

    # 4. Alive check + HTTP/HTTPS probe
    print("   [+] Alive check με httpx...")
    run_command(f"httpx-toolkit -l results/{domain}/all_subdomains.txt -silent -title -status-code -tech-detect -o results/{domain}/alive.txt")

    # 5. Screenshots
    print("   [+] Παίρνω screenshots με gowitness...")
    run_command(f"gowitness file -f results/{domain}/alive.txt --destination results/{domain}/screenshots")

    print(f"[+] Recon τελείωσε! Results → results/{domain}/")
    return f"results/{domain}"
