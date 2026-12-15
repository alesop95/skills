# Network Design & Security

At work I am the technical owner of the network: I decide the changes and apply them myself or with the support provider. I split the LAN into VLANs for staff, guests and telephony, replaced the access points with cloud-managed Wi-Fi 7 models, and administer the site firewall.

I also follow the IPsec link to an external datacenter. The topology lives in a versioned JSON file that generates the network map and the drift checks against device snapshots. The documentation is written with AI agents under my control.

I have written my own procedures for domain management: DNS, mail authentication with SPF, DKIM and DMARC, wildcard certificates, and site and hosting migration.

Outside work I designed a segmented home network with OPNsense and 802.1Q VLANs. That one is design only: the firewall has its operating system installed, but the network is not configured yet.

## Tools and technologies

VLAN 802.1Q, OPNsense, IPsec, firewall, cloud-managed Wi-Fi 7, PowerShell, Python, JSON, Markdown.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Corporate network design and documentation](https://alesop95.github.io/projects/en/company/network-infrastructure-documentation/) (10/2024 - ongoing; documentation repository since 06/2026): VLANs for staff, guests and telephony, cloud-managed Wi-Fi 7 access points, the site firewall and the IPsec tunnel to an external datacenter. I decide and apply the changes with the support provider; the topology is a JSON file that generates the map.

### Personal projects

- [home-lab-cybersec-networking](https://alesop95.github.io/projects/en/personal/home-lab-cybersec-networking/) (01/2026 - ongoing): Design of a segmented home network with an OPNsense firewall, 802.1Q VLANs and internal DNS, with alternatives compared and decisions recorded. It is design work: the firewall has its OS installed, the network is not configured, and switch and access points are not bought.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2026) I reviewed the office network and firewall configuration and designed the segmentation for the virtualization server, keeping the firewall at layer 3 and moving VLAN tagging to the switch and the hypervisor.
- (2025-2026) I maintained the remote-access setup for staff (VPN client guide, remote desktop on workstations) and the procedures for the office telephone system, including group call forwarding and outbound traffic checks.
