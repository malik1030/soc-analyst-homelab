# D4 test plan

All three tests use Notepad or `echo`. Nothing harmful runs. Clean up after each one.

## Run key (100130), PowerShell as the normal user
```powershell
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v D4Test /t REG_SZ /d "C:\Windows\System32\notepad.exe" /f
# cleanup
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v D4Test /f
```

## Startup folder (100131)
```powershell
Copy-Item C:\Windows\System32\notepad.exe "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup\d4test.exe"
# cleanup
Remove-Item "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup\d4test.exe"
```

## Suspicious service (100132), PowerShell as admin
```powershell
sc.exe create D4TestSvc binPath= "cmd.exe /c echo d4test" start= demand
# cleanup
sc.exe delete D4TestSvc
```

## Evidence to save
- [ ] One screenshot per alert → `screenshots/D4-*.png`
- [ ] Note any extra alerts (for example, built-in rules that also fired)
