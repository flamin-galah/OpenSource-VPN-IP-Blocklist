<p align="center">
  <img src="banner.png" alt="Flamin Galah" >
</p>

<p align="center">
  <a href="https://grok.x.ai"><img src="https://img.shields.io/badge/Grok-Built%20with-black?style=for-the-badge&logo=x&logoColor=white" alt="Built with Grok"></a>
  <a href="https://github.com/flamin-galah/OpenSource-VPN-IP-Blocklist"><img src="https://img.shields.io/badge/Updates-Daily-blue?style=for-the-badge" alt="Updated daily"></a>
  <a href="https://github.com/flamin-galah/OpenSource-VPN-IP-Blocklist"><img src="https://img.shields.io/badge/Open%20Source-MIT-green?style=for-the-badge" alt="Open Source"></a>
</p>

# Open Source VPN IP Blocklist

## Stats

- **Total subnets:** 31842
- **IPv4:** 20136
- **IPv6:** 11711




Aggregated VPN IP blocklist compiled from multiple open-source lists, summarized to covering subnets for efficient firewall and security use.

Generated with assistance from Grok.

## Sources

- [Joe12387/open-source-vpn-ip-lists](https://github.com/Joe12387/open-source-vpn-ip-lists) — Provider-published server/egress IPs (AirVPN, IVPN, Mullvad, NordVPN, OVPN, PIA, ProtonVPN, RiseupVPN, Surfshark, Windscribe)
- [X4BNet/lists_vpn](https://github.com/X4BNet/lists_vpn) — ASN-based VPN networks (IPv4 and IPv6)
- [NazgulCoder/IPLists](https://github.com/NazgulCoder/IPLists) — Daily updated VPN lists
- [fastasfuck-net/VPN-List](https://github.com/fastasfuck-net/VPN-List) — Aggregated VPN/proxy IPs
- [mthcht/awesome-lists (VPN)](https://github.com/mthcht/awesome-lists/tree/main/Lists/VPN) — Per-provider server lists (Mullvad, NordVPN, ProtonVPN, Surfshark)
- [cloud-ip-ranges.com](https://cloud-ip-ranges.com/categories/vpn-networks) — Provider ranges (AirVPN, Mullvad, NordVPN, Windscribe, IVPN, Tor)

## Format

- One CIDR network per line
- IPv4 aggregated to `/24` (then collapsed)
- IPv6 aggregated to `/48` (then collapsed)
- No individual host addresses (`/32` or `/128`)
- Sorted and deduplicated

## File

- `OpenSource-VPN-IP-Blocklist.txt` — Latest version (updated daily)

## Usage

Feed the list to your firewall, IDS, or security tool of choice. Suitable for network blocklists, threat intelligence feeds, and egress filtering.

## Update

## Feed URL (comment-free)

For firewall feeds that don't support comments:

```
https://raw.githubusercontent.com/flamin-galah/OpenSource-VPN-IP-Blocklist/main/OpenSource-VPN-IP-Blocklist-feed.txt
```


The list is refreshed daily.

