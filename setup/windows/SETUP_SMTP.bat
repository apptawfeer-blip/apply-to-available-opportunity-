@echo off
REM One-time setup of sending through Gmail SMTP from this computer. Double-click it.
chcp 65001 >nul
cd /d "%USERPROFILE%\Documents\amer-new-targets" || (echo Folder amer-new-targets not found in Documents & pause & exit /b 1)
set PATH=%PATH%;C:\Program Files\Git\cmd
echo [1/5] Updating the folder from GitHub...
git pull
echo [2/5] Checking Python...
py -3 --version || (echo Python is missing. Installing it... & winget install -e --id Python.Python.3.12 --source winget & echo Close this window and double-click SETUP_SMTP.bat again. & pause & exit /b 1)
py -3 -m pip install --quiet --upgrade tzdata
echo [3/5] Saving your Gmail app password on THIS computer only (file %USERPROFILE%\.amer_smtp.json, never uploaded)...
if exist "%USERPROFILE%\.amer_smtp.json" (echo Already saved. Delete that file to change it.) else (
  powershell -NoProfile -ExecutionPolicy Bypass -Command "$p = Read-Host 'Paste the 16-letter Gmail app password for alsaydhamr77@gmail.com' -AsSecureString; $t=[Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($p)); @{user='alsaydhamr77@gmail.com'; password=($t -replace ' ','')} | ConvertTo-Json | Out-File -Encoding ascii \"$env:USERPROFILE\.amer_smtp.json\"; Write-Host 'Saved.'"
)
echo [4/5] Testing Gmail SMTP and IMAP (sends one test email to yourself)...
py -3 scripts\smtp_sender.py test --to alsaydhamr77@gmail.com
echo [5/5] Scheduling the hourly send at minute 10 of every hour...
schtasks /Create /F /TN "Amer SMTP Send" /TR "\"%USERPROFILE%\Documents\amer-new-targets\setup\windows\smtp_hourly.bat\"" /SC HOURLY /ST 00:10
powershell -NoProfile -ExecutionPolicy Bypass -Command "$s=New-ScheduledTaskSettingsSet -WakeToRun -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 55); Set-ScheduledTask -TaskName 'Amer SMTP Send' -Settings $s | Out-Null"
echo.
echo Done. Check your inbox for the test email. Log: %USERPROFILE%\Documents\amer_smtp.log
pause
