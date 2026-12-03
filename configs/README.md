# Configs

| File | Goes on | Purpose |
|---|---|---|
| [wazuh/local_rules.xml](wazuh/local_rules.xml) | wazuh-server: `/var/ossec/etc/rules/` | All custom detection rules (D1, D3, D4, D5, D6, D7) |
| [wazuh/agent-windows-ossec.conf](wazuh/agent-windows-ossec.conf) | win-endpoint agent | Collect Sysmon + PowerShell Operational logs |
| [wazuh/agent-linux-ossec.conf](wazuh/agent-linux-ossec.conf) | linux-endpoint agent | Collect Suricata eve.json, real-time FIM on sudoers |
| [suricata/local.rules](suricata/local.rules) | linux-endpoint: `/var/lib/suricata/rules/` | Port scan + SSH connection flood signatures |
| [sysmon/README.md](sysmon/README.md) | win-endpoint | Which Sysmon config I use and why |

Everything here is sanitised: no passwords, agent keys (`client.keys`), certificates or API tokens. Only the parts I changed from the defaults are included, with a comment explaining each one.
