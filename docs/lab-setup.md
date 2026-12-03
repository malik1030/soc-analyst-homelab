# Lab build guide

> **Status:** Parts 1–3 are written and ready to follow. Parts 4–7 are an outline. I'll finish them in Phase 2 using the exact commands and versions I actually used, after testing them on a clean build.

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
| wazuh-server | 6144 MB (minimum 4096) | 2 | 50 GB | NAT Network → soc-lab |
| win-endpoint | 4096 MB | 2 | 64 GB | NAT Network → soc-lab |
| linux-endpoint | 2048 MB | 1 | 25 GB | NAT Network → soc-lab |
| kali-attacker | 2048 MB | 2 | (pre-built) | NAT Network → soc-lab |

For Windows 11, VirtualBox 7 adds TPM 2.0 and Secure Boot automatically when you choose the "Windows 11" type.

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

## Part 4: Install Wazuh (outline, to be completed in Phase 2)

- Use the official **quickstart (installation assistant)** for the current 4.x release. Copy the exact command from the Wazuh docs for that version and record the version number here.
- The installer prints the `admin` password once. **Store it in a password manager. Never put it in this repo.**
- Check by opening `https://127.0.0.1:8443` on the host.

## Part 5: Windows endpoint (outline)

- Install Sysmon with a community configuration (SwiftOnSecurity or sysmon-modular). I'll document which one I chose and why.
- Turn on PowerShell Script Block Logging (Event ID 4104) with `gpedit.msc`.
- Install the Wazuh agent and add the Sysmon and PowerShell event channels to its `ossec.conf`.

## Part 6: Linux endpoint (outline)

- Enable SSH. Install Suricata and update its rules with `suricata-update`.
- Install the Wazuh agent and add `/var/log/suricata/eve.json` as a JSON log source.

## Part 7: Snapshot everything

Take a VirtualBox snapshot of every VM named `clean-baseline` before running any simulation. That way any test can be undone in seconds.
