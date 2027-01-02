<p align="center">
  <img src="banner.png" alt="Flamin Galah" >
</p>

<p align="center">
  <a href="https://grok.x.ai"><img src="https://img.shields.io/badge/Grok-Built%20with-black?style=for-the-badge&logo=x&logoColor=white" alt="Built with Grok"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="https://github.com/flamin-galah/OpenSource-VPN-IP-Blocklist"><img src="https://img.shields.io/badge/Updates-Daily-blue?style=for-the-badge" alt="Updated daily"></a>
  <a href="https://github.com/flamin-galah/OpenSource-VPN-IP-Blocklist"><img src="https://img.shields.io/badge/Open%20Source-MIT-green?style=for-the-badge" alt="Open Source"></a>
</p>

# Open Source VPN IP Blocklist

Aggregated VPN IP blocklist compiled from multiple open-source lists, summarized to covering subnets for efficient firewall and security use.

## Stats

- **Total subnets:** 117871
- **IPv4:** 84480
- **IPv6:** 33391





















## Sources

- [cloud-ip-ranges.com](https://cloud-ip-ranges.com/categories/vpn-networks) — VPN providers (AirVPN, IVPN, Mullvad, NordVPN, OVPN, PIA, Windscribe)
- [Joe12387/open-source-vpn-ip-lists](https://github.com/Joe12387/open-source-vpn-ip-lists) — Provider-published server/egress IPs
- [X4BNet/lists_vpn](https://github.com/X4BNet/lists_vpn) — ASN-based VPN networks
- [tn3w/ProtonVPN-IPs](https://github.com/tn3w/ProtonVPN-IPs) — ProtonVPN ranges
- [NazgulCoder/IPLists](https://github.com/NazgulCoder/IPLists) — Daily updated VPN lists
- Surfshark AS209854 (Cyberzone) — aggregated prefixes from ipverse, with Google ranges filtered out
- [Tarragon CTI Big VPN list](https://api-v3.tarragon-cti.uk/tarragon/Big-VPN-list.txt) — OSINT VPN + datacenter ranges

## Format

- One CIDR network per line
- Collapsed to minimal covering subnets
- Sorted and deduplicated

## File

`OpenSource-VPN-IP-Blocklist.txt`

Feed URL:
```
https://raw.githubusercontent.com/flamin-galah/OpenSource-VPN-IP-Blocklist/main/OpenSource-VPN-IP-Blocklist.txt
```

## Update

The list is refreshed daily.
