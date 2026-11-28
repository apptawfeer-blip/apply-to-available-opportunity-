@echo off
REM Lets the hourly "Amer SMTP Send" task wake the computer from Sleep, and run as soon as possible after a missed time.
REM Also turns on Windows wake timers (plugged in and on battery). Run once, by double-click (accept the admin prompt).
net session >nul 2>&1 || (powershell -NoProfile -Command "Start-Process '%~f0' -Verb RunAs" & exit /b)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t=Get-ScheduledTask -TaskName 'Amer SMTP Send'; $t.Settings.WakeToRun=$true; $t.Settings.StartWhenAvailable=$true; $t.Settings.DisallowStartIfOnBatteries=$false; $t.Settings.StopIfGoingOnBatteries=$false; Set-ScheduledTask -InputObject $t | Out-Null; Write-Host 'Amer SMTP Send: wake from sleep ON'"
powercfg /SETACVALUEINDEX SCHEME_CURRENT SUB_SLEEP RTCWAKE 1
powercfg /SETDCVALUEINDEX SCHEME_CURRENT SUB_SLEEP RTCWAKE 1
powercfg /SETACTIVE SCHEME_CURRENT
echo Wake timers ON.
powershell -NoProfile -Command "(Get-ScheduledTask -TaskName 'Amer SMTP Send').Settings | Select-Object WakeToRun,StartWhenAvailable | Format-List"
pause
