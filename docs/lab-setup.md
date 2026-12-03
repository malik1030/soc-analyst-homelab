# Lab build guide

> **Status:** All parts are written. Commands come from the official docs (Wazuh 4.14) or were tested offline where noted. Steps I haven't yet run on my own build are marked **(not yet run)** and will be updated with what actually happened.

## What you need

- Windows 10/11 PC with **16 GB RAM** and about **150 GB free disk**
- Hardware virtualisation (VT-x / AMD-V) enabled in BIOS. Check in Task Manager → Performance → CPU → "Virtualization: Enabled"
- [VirtualBox 7.x](https://www.virtualbox.org/wiki/Downloads) and its Extension Pack
- ISOs:
  - Ubuntu Server 24.04 LTS (used twice: Wazuh server and Linux endpoint)
  - Windows 11 Enterprise evaluation, the free 90-day version from the Microsoft Evaluation Center
  - Kali Linux, the pre-built VirtualBox image

## Part 1: Create the isolated lab network

Open PowerShell on the host. VirtualBox's command-line tool is in its install folder:

```powershell
cd "C:\Program Files\Oracle\VirtualBox"

# Create an isolated NAT Network with no DHCP (every VM gets a static IP)
.\VBoxManage.exe natnetwork add --netname soc-lab --network "10.10.10.0/24" --enable --dhcp off

# Let only this PC (127.0.0.1) reach the Wazuh dashboard, on port 8443
.\VBoxManage.exe natnetwork modify --netname soc-lab --port-forward-4 "wazuh-dash:tcp:[127.0.0.1]:8443:[10.10.10.10]:443"

# Check it
.\VBoxManage.exe natnetwork list
```

**Why bind the port-forward to 127.0.0.1?** If you leave the host IP blank, anyone on your home Wi-Fi could reach the Wazuh login page. Binding to localhost means only you, sitting at this PC, can open it.

In a NAT Network, VirtualBox uses **10.10.10.1** as the gateway and DNS server. Every VM uses that address for both.

## Part 2: Create the VMs

| VM | RAM | CPUs | Disk | Network adapter |
|---|---|---|---|---|
| wazuh-server | 6144 MB (official: 8192) | 2–4 | 50 GB | NAT Network → soc-lab |
| win-endpoint | 4096 MB | 2 | 64 GB | NAT Network → soc-lab |
| linux-endpoint | 2048 MB | 1 | 25 GB | NAT Network → soc-lab |
| kali-attacker | 2048 MB | 2 | (pre-built) | NAT Network → soc-lab |

For Windows 11, VirtualBox 7 adds TPM 2.0 and Secure Boot automatically when you choose the "Windows 11" type.

**About the Wazuh RAM.** Wazuh's quickstart recommends **4 vCPU, 8 GiB RAM and 50 GB of disk** for 1–25 agents. This lab has only 2 agents and a 16 GB host, so I start at 6 GB. If the dashboard is slow, or the indexer keeps restarting (`sudo systemctl status wazuh-indexer`), give it 8 GB and shut Kali down while it isn't needed.

## Part 3: Give each VM a static IP

**Ubuntu (wazuh-server and linux-endpoint):** edit `/etc/netplan/50-cloud-init.yaml`. The interface name may be `enp0s3` or similar, so check with `ip a` first.

```yaml
network:
  version: 2
  ethernets:
    enp0s3:
      dhcp4: false
      addresses: [10.10.10.10/24]      # use 10.10.10.30/24 on linux-endpoint
      routes:
        - to: default
          via: 10.10.10.1
      nameservers:
        addresses: [10.10.10.1]
```

```bash
sudo netplan apply
ping -c 3 10.10.10.1 && ping -c 3 ubuntu.com
```

**Windows:** Settings → Network → Ethernet → IP assignment → Manual → IPv4: `10.10.10.20`, mask `255.255.255.0`, gateway `10.10.10.1`, DNS `10.10.10.1`.

**Kali:** set `10.10.10.50/24` the same way, in the network manager or `/etc/network/interfaces`.

**Check:** every VM should be able to ping 10.10.10.10.

## Part 4: Install Wazuh (not yet run)

On wazuh-server:

```bash
sudo apt update && sudo apt install -y curl
curl -sO https://packages.wazuh.com/4.14/wazuh-install.sh && sudo bash ./wazuh-install.sh -a
```

`-a` installs all three parts (indexer, manager, dashboard) on one machine. It takes 10–20 minutes. At the end it prints the `admin` password **once**.
- Store it in a password manager. **Never put it in this repo.** The `.gitignore` blocks the usual password and key files, but it can't catch a password pasted into a README.
- Check: open `https://127.0.0.1:8443` on the host. The certificate warning is expected, because it's self-signed.
- Record the exact version: `sudo /var/ossec/bin/wazuh-control info`.

Install the custom rules:
```bash
sudo cp local_rules.xml /var/ossec/etc/rules/local_rules.xml     # from configs/wazuh/
sudo /var/ossec/bin/wazuh-analysisd -t                           # syntax check: must say nothing bad
sudo systemctl restart wazuh-manager
```

## Part 5: Windows endpoint (not yet run)

1. **Sysmon:** follow [configs/sysmon/README.md](../configs/sysmon/README.md).
2. **PowerShell script block logging:** run `gpedit.msc`, go to Computer Configuration → Administrative Templates → Windows Components → Windows PowerShell, and enable **Turn on PowerShell Script Block Logging**.
3. **Wazuh agent:** in the dashboard, open *Agents → Deploy new agent*, choose Windows, set the server address to `10.10.10.10`, and run the PowerShell command it generates as admin.
4. Add the blocks from [configs/wazuh/agent-windows-ossec.conf](../configs/wazuh/agent-windows-ossec.conf) to the agent config, then run `Restart-Service -Name wazuh`.
5. Check: the agent shows **Active** in the dashboard, and Sysmon events appear under Threat Hunting.

## Part 6: Linux endpoint (not yet run)

```bash
sudo apt install -y openssh-server
sudo add-apt-repository -y ppa:oisf/suricata-stable && sudo apt install -y suricata
sudo suricata-update                       # downloads the free ET Open ruleset
```

1. In `/etc/suricata/suricata.yaml`: set `HOME_NET: "[10.10.10.0/24]"`, set the `af-packet` interface to your NIC (`ip a`), and add `local.rules` under `rule-files:`.
2. Copy [configs/suricata/local.rules](../configs/suricata/local.rules) to `/var/lib/suricata/rules/local.rules`.
3. Test and start: `sudo suricata -T -c /etc/suricata/suricata.yaml && sudo systemctl restart suricata`.
4. Install the Wazuh agent (dashboard → Deploy new agent → Linux DEB, server `10.10.10.10`).
5. Add the blocks from [configs/wazuh/agent-linux-ossec.conf](../configs/wazuh/agent-linux-ossec.conf), then run `sudo systemctl restart wazuh-agent`.

## Part 7: Snapshot everything

Take a VirtualBox snapshot of every VM named `clean-baseline` before running any simulation. That way any test can be undone in seconds.

## Part 8: Run the offline tests (optional, any Linux machine)

```bash
sudo apt install -y suricata pcre2-utils python3-pip
pip install pytest scapy
pytest tests/ -v
```
These check the rule regexes with PCRE2 and run the Suricata rules against a synthetic pcap. They prove the *patterns* work. The detection folders show whether the *whole pipeline* works in the live lab.
