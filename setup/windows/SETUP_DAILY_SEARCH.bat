@echo off
REM One-time setup: double-click this file. It updates the folder, schedules the daily Chrome job search
REM at 10:15 (wakes the computer from sleep), and runs one test now.
chcp 65001 >nul
cd /d "%USERPROFILE%\Documents\amer-new-targets" || (echo Folder amer-new-targets not found in Documents & pause & exit /b 1)
echo [1/3] Updating the folder from GitHub...
"C:\Program Files\Git\cmd\git.exe" pull
echo [2/3] Scheduling the daily search at 10:15 (wakes the computer from sleep)...
powershell -NoProfile -ExecutionPolicy Bypass -Command "$a=New-ScheduledTaskAction -Execute '%USERPROFILE%\Documents\amer-new-targets\setup\windows\daily_chrome_search.bat'; $t=New-ScheduledTaskTrigger -Daily -At 10:15; $s=New-ScheduledTaskSettingsSet -WakeToRun -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 1); Register-ScheduledTask -TaskName 'Amer Chrome Job Search' -Action $a -Trigger $t -Settings $s -Force | Out-Null; Write-Host 'Scheduled: Amer Chrome Job Search, daily 10:15'"
echo [3/3] Running one test now (keep Chrome open; this can take several minutes)...
call "%USERPROFILE%\Documents\amer-new-targets\setup\windows\daily_chrome_search.bat"
echo.
echo Done. Opening the log - send its last lines to Claude if something failed.
start notepad "%USERPROFILE%\Documents\amer_chrome_search.log"
pause
