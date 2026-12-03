# Architecture

## Lab layout

```mermaid
flowchart LR
    subgraph HOST["Windows host PC · 16 GB RAM · VirtualBox"]
        subgraph NET["NAT Network 'soc-lab' · 10.10.10.0/24"]
            WZ["wazuh-server<br/>Ubuntu 24.04<br/>Manager + Indexer + Dashboard<br/>10.10.10.10"]
            WIN["win-endpoint<br/>Windows 11<br/>Sysmon + Wazuh agent<br/>10.10.10.20"]
            LIN["linux-endpoint<br/>Ubuntu 24.04<br/>SSH + Suricata + Wazuh agent<br/>10.10.10.30"]
            KALI["kali-attacker<br/>Kali Linux<br/>10.10.10.50"]
        end
        BROWSER["Analyst browser<br/>on the host"]
    end

    KALI -. "controlled simulations" .-> WIN
    KALI -. "controlled simulations" .-> LIN
    WIN -- "agent events · 1514/tcp" --> WZ
    LIN -- "agent events + Suricata eve.json · 1514/tcp" --> WZ
    BROWSER -- "HTTPS · port-forward 8443 → 443" --> WZ
```

## How a log becomes an alert

This is the path every detection in this lab follows. Knowing it well makes troubleshooting much easier: if an alert doesn't show up, you check each hop in order.

```mermaid
flowchart LR
    A["Event happens<br/>(e.g. PowerShell runs)"] --> B["Logged locally<br/>Sysmon / Security log /<br/>auth.log / eve.json"]
    B --> C["Wazuh agent<br/>reads the log"]
    C --> D["Wazuh manager<br/>decoders extract fields"]
    D --> E["Rules match fields<br/>assign level + ATT&CK ID"]
    E --> F["alerts.json"]
    F --> G["Wazuh indexer<br/>(OpenSearch)"]
    G --> H["Dashboard<br/>analyst investigates"]
```

| Hop | Where to check when something's missing |
|---|---|
| Event logged locally | Windows Event Viewer → Applications and Services → Microsoft → Windows → Sysmon; `/var/log/auth.log`; `/var/log/suricata/eve.json` |
| Agent reads it | Agent's `ossec.conf` `<localfile>` blocks; agent status in the dashboard |
| Decoded and matched | `/var/ossec/bin/wazuh-logtest` on the manager: paste the raw log line and see which decoder and rule fire |
| Alert written | `/var/ossec/logs/alerts/alerts.json` on the manager |
| Indexed and visible | Dashboard → Threat Hunting → Events |

## Design decisions

**One isolated NAT Network.** The VMs can reach each other and the internet (for updates), but devices on my home network can't reach them. The only way in from the host is through specific port-forwards. That keeps attack simulations contained.

**Wazuh all-in-one on Ubuntu instead of Docker on the host.** Version 1 ran Wazuh in Docker on Kali, and most of my troubleshooting time went into container and certificate problems, not security work. A dedicated VM with Wazuh's installation assistant is closer to how it's commonly deployed and is easier for others to reproduce.

**Separate attacker VM.** Keeping Kali separate means the network logs show a clear source IP (10.10.10.50) for every simulation. Separating "attacker" traffic from normal endpoint behaviour is part of what I'm practising.

**Suricata on the Linux endpoint, not as a network tap.** VirtualBox doesn't give you a proper switch SPAN port. Running Suricata on the endpoint means it only sees that host's traffic, which is enough for this lab. The network lab ([network-security-monitoring-lab](https://github.com/malik1030/network-security-monitoring-lab)) covers network-wide monitoring with pfSense.

**Static IPs.** A fixed address for every VM makes alerts and timelines easy to read, and means investigations never have to work out "which machine was that?"

## RAM budget (16 GB host)

| Running | Approx. RAM |
|---|---|
| Wazuh server | 6 GB (official recommendation 8 GB) |
| Windows endpoint | 4 GB |
| Linux endpoint | 2 GB |
| Kali | 2 GB |
| **Total with everything on** | **12–14 GB** |

The host needs to keep 3–4 GB for itself. In practice, I only start Kali when I'm running a simulation.

## Ports

| Port | Used by |
|---|---|
| 1514/tcp | Agents send events to the manager |
| 1515/tcp | Agent enrolment |
| 55000/tcp | Wazuh API |
| 443/tcp | Wazuh dashboard (forwarded to host port 8443) |
