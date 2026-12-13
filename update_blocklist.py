#!/usr/bin/env python3
"""
OpenSource-VPN-IP-Blocklist updater
Run locally: python3 update_blocklist.py

Requirements:
- Python 3.8+
- git configured with push access to the repo
- Network access
"""

import ipaddress
import json
import subprocess
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from datetime import datetime

REPO_URL = "https://github.com/flamin-galah/OpenSource-VPN-IP-Blocklist.git"
REPO_DIR = Path.home() / "OpenSource-VPN-IP-Blocklist"
WORK_DIR = Path("/tmp/vpn-blocklist-update")

SOURCES = {
    # cloud-ip-ranges VPN providers
    "cloud_airvpn": "https://cloud-ip-ranges.com/download/airvpn.txt",
    "cloud_ivpn": "https://cloud-ip-ranges.com/download/ivpn.txt",
    "cloud_mullvad": "https://cloud-ip-ranges.com/download/mullvad.txt",
    "cloud_nordvpn": "https://cloud-ip-ranges.com/download/nordvpn.txt",
    "cloud_ovpn": "https://cloud-ip-ranges.com/download/ovpn-com.txt",
    "cloud_pia": "https://cloud-ip-ranges.com/download/private-internet-access.txt",
    "cloud_windscribe": "https://cloud-ip-ranges.com/download/windscribe.txt",
    # X4BNet
    "x4b_ipv4": "https://raw.githubusercontent.com/X4BNet/lists_vpn/main/output/vpn/ipv4.txt",
    "x4b_ipv6": "https://raw.githubusercontent.com/X4BNet/lists_vpn/main/output/vpn/ipv6.txt",
    # ProtonVPN
    "proton": "https://raw.githubusercontent.com/tn3w/ProtonVPN-IPs/master/protonvpn_ip_ranges.txt",
    # NazgulCoder
    "nazgul_ipv4": "https://raw.githubusercontent.com/NazgulCoder/IPLists/main/output/vpn-ipv4.txt",
    "nazgul_ipv6": "https://raw.githubusercontent.com/NazgulCoder/IPLists/main/output/vpn-ipv6.txt",
    # Surfshark own ASN (AS209854 / Cyberzone) — filtered below
    "surfshark_asn_v4": "https://raw.githubusercontent.com/ipverse/as-ip-blocks/master/as/209854/ipv4-aggregated.txt",
    "surfshark_asn_v6": "https://raw.githubusercontent.com/ipverse/as-ip-blocks/master/as/209854/ipv6-aggregated.txt",
}

# Joe12387 providers
JOE_PROVIDERS = ["airvpn", "ivpn", "mullvad", "nordvpn", "ovpn", "pia", "protonvpn", "riseupvpn", "surfshark", "windscribe"]
for p in JOE_PROVIDERS:
    SOURCES[f"joe_{p}"] = f"https://raw.githubusercontent.com/Joe12387/open-source-vpn-ip-lists/master/{p}.txt"


def download(url, dest):
    try:
        urllib.request.urlretrieve(url, dest)
        return True
    except Exception as e:
        print(f"  Failed: {url} ({e})")
        return False


def lookup_prefix(ip):
    """Look up covering prefix and ASN via RIPE."""
    try:
        url = f"https://stat.ripe.net/data/prefix-overview/data.json?resource={ip}"
        with urllib.request.urlopen(url, timeout=15) as resp:
            data = json.load(resp)
            d = data.get("data", {})
            prefix = d.get("resource", "")
            asns = d.get("asns", [])
            if asns:
                asn = asns[0].get("asn")
                holder = asns[0].get("holder", "")[:40].replace("\n", " ")
                return prefix, asn, holder
            return prefix, None, None
    except:
        return None, None, None


def parse_networks(files):
    """Parse all downloaded files into network objects.
    Filters out known Google ranges that break Android connectivity checks.
    """
    # Ranges previously removed because they blocked connectivitycheck.gstatic.com
    EXCLUDE = [
        ipaddress.ip_network("142.250.0.0/15"),
        ipaddress.ip_network("172.216.0.0/15"),
        ipaddress.ip_network("216.58.192.0/19"),
    ]

    v4, v6 = [], []
    for f in files:
        if not f.exists():
            continue
        for line in f.read_text(errors="ignore").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            token = line.split()[0].split(",")[0]
            if not token:
                continue
            try:
                if "/" not in token:
                    ip = ipaddress.ip_address(token)
                    token = f"{token}/32" if ip.version == 4 else f"{token}/128"
                net = ipaddress.ip_network(token, strict=False)

                # Skip anything that overlaps the excluded Google ranges
                if any(net.overlaps(ex) for ex in EXCLUDE):
                    continue

                (v4 if net.version == 4 else v6).append(net)
            except:
                continue
    return v4, v6


def main():
    print("=== OpenSource-VPN-IP-Blocklist Updater ===\n")

    # Setup work dir
    WORK_DIR.mkdir(exist_ok=True)
    sources_dir = WORK_DIR / "sources"
    sources_dir.mkdir(exist_ok=True)

    # Download sources
    print("Downloading sources...")
    for name, url in SOURCES.items():
        dest = sources_dir / f"{name}.txt"
        print(f"  {name}")
        download(url, dest)

    # Parse and collapse
    print("\nParsing and collapsing...")
    v4, v6 = parse_networks(sources_dir.glob("*.txt"))
    print(f"  Raw: IPv4={len(v4)}, IPv6={len(v6)}")

    c4 = sorted(ipaddress.collapse_addresses(v4), key=lambda n: (n.network_address, n.prefixlen))
    c6 = sorted(ipaddress.collapse_addresses(v6), key=lambda n: (n.network_address, n.prefixlen))
    print(f"  Collapsed: IPv4={len(c4)}, IPv6={len(c6)}")

    # Find /32s that need covering prefix lookup
    v4_32s = [str(n.network_address) for n in c4 if n.prefixlen == 32]
    print(f"  /32s to convert: {len(v4_32s)}")

    # Lookup covering prefixes for /32s
    covering = {}
    if v4_32s:
        print("\nLooking up covering prefixes...")
        with ThreadPoolExecutor(max_workers=6) as ex:
            futures = {ex.submit(lookup_prefix, ip): ip for ip in v4_32s}
            done = 0
            for f in as_completed(futures):
                ip = futures[f]
                prefix, asn, holder = f.result()
                if prefix and "/" in prefix:
                    covering[ip] = (prefix, asn, holder)
                done += 1
                if done % 100 == 0:
                    print(f"  {done}/{len(v4_32s)}")

    # Build final list
    print("\nBuilding final list...")
    final = []
    comments = {}

    # Add non-/32 networks
    for n in c4:
        if n.prefixlen == 32:
            ip = str(n.network_address)
            if ip in covering:
                prefix, asn, holder = covering[ip]
                try:
                    net = ipaddress.ip_network(prefix, strict=False)
                    final.append(net)
                    if asn:
                        comments[str(net)] = f"AS{asn} - {holder}"
                except:
                    final.append(n)
            else:
                final.append(n)
        else:
            final.append(n)

    final.extend(c6)

    # Collapse again
    v4_final = sorted([n for n in final if n.version == 4], key=lambda n: (n.network_address, n.prefixlen))
    v6_final = sorted([n for n in final if n.version == 6], key=lambda n: (n.network_address, n.prefixlen))
    collapsed = list(ipaddress.collapse_addresses(v4_final)) + list(ipaddress.collapse_addresses(v6_final))
    collapsed = sorted(collapsed, key=lambda n: (n.version, n.network_address, n.prefixlen))

    print(f"  Final: {len(collapsed)} networks")

    # Write file
    header = f"""# Flamin Galah - Open Source VPN IP Blocklist
# https://raw.githubusercontent.com/flamin-galah/OpenSource-VPN-IP-Blocklist/main/OpenSource-VPN-IP-Blocklist.txt
# https://github.com/flamin-galah/OpenSource-VPN-IP-Blocklist
# Sources: cloud-ip-ranges.com, Joe12387, X4BNet, tn3w/ProtonVPN-IPs, NazgulCoder, Surfshark AS209854
# Updated: {datetime.now().strftime('%Y-%m-%d')}
# Format: one CIDR per line
#
"""
    lines = [header.strip()]
    for n in collapsed:
        key = str(n)
        if key in comments:
            lines.append(f"{key}  # {comments[key]}")
        else:
            lines.append(key)

    output = WORK_DIR / "OpenSource-VPN-IP-Blocklist.txt"
    output.write_text("\n".join(lines) + "\n")

    # Clone or pull repo
    print("\nUpdating repository...")
    if not REPO_DIR.exists():
        subprocess.run(["git", "clone", REPO_URL, str(REPO_DIR)], check=True)
    else:
        subprocess.run(["git", "-C", str(REPO_DIR), "pull"], check=True)

    # Copy file
    dest = REPO_DIR / "OpenSource-VPN-IP-Blocklist.txt"
    dest.write_text(output.read_text())

    # Update README stats
    readme = REPO_DIR / "README.md"
    if readme.exists():
        total = len(collapsed)
        v4_count = sum(1 for n in collapsed if n.version == 4)
        v6_count = sum(1 for n in collapsed if n.version == 6)
        content = readme.read_text()
        import re
        new_stats = f"""## Stats

- **Total subnets:** {total}
- **IPv4:** {v4_count}
- **IPv6:** {v6_count}
"""
        content = re.sub(r"## Stats\n\n(- \*\*.*\n)+", new_stats + "\n", content)
        readme.write_text(content)

    # Commit and push
    subprocess.run(["git", "-C", str(REPO_DIR), "add", "."], check=True)
    result = subprocess.run(
        ["git", "-C", str(REPO_DIR), "commit", "-m", f"Daily update {datetime.now().strftime('%Y-%m-%d')}"],
        capture_output=True, text=True
    )
    if result.returncode == 0:
        subprocess.run(["git", "-C", str(REPO_DIR), "push"], check=True)
        print("  Pushed to repository")
    else:
        print("  No changes to commit")

    print("\nDone!")


if __name__ == "__main__":
    main()
