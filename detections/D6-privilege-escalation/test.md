# D6 test plan

## Windows (PowerShell as admin on win-endpoint)
```powershell
net user d6test * /add                        # prompts for a password: use a throwaway
net localgroup Administrators d6test /add     # expect 60109 (user created) + 100140
# cleanup
net localgroup Administrators d6test /delete
net user d6test /delete
```

## Linux (linux-endpoint)
```bash
sudo useradd -m d6test
sudo usermod -aG sudo d6test                                          # expect 100141
echo 'd6test ALL=(ALL) NOPASSWD:ALL' | sudo tee /etc/sudoers.d/90-d6test   # expect 100142
# cleanup
sudo rm /etc/sudoers.d/90-d6test && sudo userdel -r d6test
```

## Logic check (wazuh-logtest, hand-written line)
```
Dec  3 11:00:00 linux-endpoint usermod[2222]: add 'd6test' to group 'sudo'
```
Expected: 2946 → 2947 → **100141**.

## Evidence to save
- [ ] Alerts 100140, 100141, 100142 → `screenshots/D6-*.png`
- [ ] The 4732 event showing `TargetSid S-1-5-32-544`
- [ ] Time between the sudoers change and the alert (shows real-time FIM working)
