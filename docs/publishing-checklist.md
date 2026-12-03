# Publishing checklist

I go through this before every push. A lab repo can leak real secrets just as easily as a production one.

## Secrets
- [ ] No passwords: Wazuh `admin`, pfSense, VM logins
- [ ] No Wazuh agent keys (`client.keys`) or enrolment passwords
- [ ] No private keys or certificates (`*.pem`, `*.key`)
- [ ] No API tokens
- [ ] The automatic secret scan (GitHub Action running gitleaks) passes

## Personal and network details
- [ ] No real home public IP address. Lab IPs (10.10.10.x, 10.20.x.x) are fine
- [ ] No home Wi-Fi name, router model or MAC addresses
- [ ] Screenshots checked for browser tabs, usernames, email addresses and notifications
- [ ] Packet captures only from the isolated lab, and opened in Wireshark before committing to check for anything leaving the lab

## Honesty
- [ ] Simulated activity is labelled as simulated
- [ ] Every "done" item has real evidence behind it
- [ ] Results I didn't get are not described as if I did

## Quality
- [ ] Commands in guides were copied from my own terminal, not retyped from memory
- [ ] Links work
- [ ] Spelling checked
