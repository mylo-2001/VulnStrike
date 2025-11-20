import os
from datetime import datetime

def generate_html_report(domain, recon_path):
    date = datetime.now().strftime("%Y-%m-%d %H:%M")
    alive = len(open(f"{recon_path}/alive.txt").readlines()) if os.path.exists(f"{recon_path}/alive.txt") else 0
    subs  = len(open(f"{recon_path}/all_subdomains.txt").readlines()) if os.path.exists(f"{recon_path}/all_subdomains.txt") else 0
    log4shell = "YES (auto-exploited)" if os.path.exists(f"{recon_path}/log4shell.txt") else "No"

    html = f"""
<!DOCTYPE html>
<html><head><title>VulnStrike Report - {domain}</title>
<style>body{{font-family:Arial;background:#111;color:#0f0;margin:40px}}
h1{{color:#f00}} table{{border-collapse:collapse;width:100%}} td,th{{border:1px solid #0f0;padding:10px}}
</style></head><body>
<h1>✪ VulnStrike Automated Assessment</h1>
<p><b>Target:</b> {domain} • <b>Date:</b> {date} • <b>Author:</b> mylo</p>
<hr><table>
<tr><th>Metric</th><th>Result</th></tr>
<tr><td>Subdomains discovered</td><td><b>{subs}</b></td></tr>
<tr><td>Live hosts</td><td><b>{alive}</b></td></tr>
<tr><td>Log4Shell detected</td><td><b>{log4shell}</b></td></tr>
<tr><td>Screenshots taken</td><td><b>{alive}</b></td></tr>
</table>
<h2>Next steps</h2>
<ul><li>Check results/{domain}/screenshots/</li>
<li>Check nc listener for reverse shells</li></ul>
<p><i>Tool 100% written from scratch in Python • 2025</i></p>
</body></html>
    """
    with open(f"results/{domain}_VulnStrike_Report.html", "w") as f:
        f.write(html)
    print(f"[+] HTML Report → results/{domain}_VulnStrike_Report.html")
