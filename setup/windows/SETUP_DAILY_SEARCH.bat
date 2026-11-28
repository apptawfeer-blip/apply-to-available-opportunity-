@echo off
REM One-time setup (already done on 28/11 - only needed again on a new computer).
REM Schedules the single daily task "Amer Chrome Job Search" at 10:05 (wakes the computer), then runs one test now.
chcp 65001 >nul
cd /d "%USERPROFILE%\Documents\amer-new-targets" || (echo Folder amer-new-targets not found in Documents & pause & exit /b 1)
echo [1/3] Updating the folder from GitHub...
"C:\Program Files\Git\cmd\git.exe" pull
echo [2/3] Scheduling the daily search at 10:05...
powershell -NoProfile -ExecutionPolicy Bypass -Command "$a=New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -ExecutionPolicy Bypass -File \"%USERPROFILE%\Documents\amer-new-targets\scripts\run_chrome_jobs.ps1\"' -WorkingDirectory '%USERPROFILE%\Documents\amer-new-targets'; $t=New-ScheduledTaskTrigger -Daily -At 10:05; $s=New-ScheduledTaskSettingsSet -WakeToRun -StartWhenAvailable -MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 55); Register-ScheduledTask -TaskName 'Amer Chrome Job Search' -Action $a -Trigger $t -Settings $s -Force | Out-Null; Write-Host 'Scheduled: Amer Chrome Job Search, daily 10:05'"
echo [3/3] Running one test now (this can take up to 50 minutes)...
call "%USERPROFILE%\Documents\amer-new-targets\setup\windows\daily_chrome_search.bat"
echo.
echo Done. Logs: %LOCALAPPDATA%\amer-chrome-jobs\logs
start "" "%LOCALAPPDATA%\amer-chrome-jobs\logs"
pause
