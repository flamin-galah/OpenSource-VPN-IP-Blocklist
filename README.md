# Open Source VPN IP Blocklist

Aggregated VPN IP blocklist compiled from multiple open-source lists, summarized to covering subnets for efficient firewall and security use.

## Sources

- [Joe12387/open-source-vpn-ip-lists](https://github.com/Joe12387/open-source-vpn-ip-lists) — Provider-published server/egress IPs
- [X4BNet/lists_vpn](https://github.com/X4BNet/lists_vpn) — ASN-based VPN networks
- [NazgulCoder/IPLists](https://github.com/NazgulCoder/IPLists) — Daily updated VPN lists
- [fastasfuck-net/VPN-List](https://github.com/fastasfuck-net/VPN-List) — Aggregated VPN/proxy IPs

## Format

- One CIDR network per line
- IPv4 aggregated to `/24` (then collapsed)
- IPv6 aggregated to `/48` (then collapsed)
- No individual host addresses (`/32` or `/128`)
- Sorted and deduplicated

## Files

- `OpenSource-VPN-IP-Blocklist.txt` — Latest version
- `OpenSource-VPN-IP-Blocklist-YYYY-MM-DD.txt` — Dated snapshots

## Usage

Feed the list to your firewall, IDS, or security tool of choice. Suitable for network blocklists, threat intelligence feeds, and egress filtering.

Updated daily.
