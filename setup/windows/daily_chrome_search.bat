@echo off
REM Daily Chrome job search on the user's computer (runs at 10:15 via Windows Task Scheduler).
REM Searches the logged-in job sites with Claude in Chrome and pushes output/jobs/chrome_inbox/<date>.json to GitHub.
REM The cloud session merges it at 11:00. It never applies to jobs.
chcp 65001 >nul
set LOG=%USERPROFILE%\Documents\amer_chrome_search.log
cd /d "%USERPROFILE%\Documents\amer-new-targets" || exit /b 1
echo ===== %DATE% %TIME% ===== >> "%LOG%"
"C:\Program Files\Git\cmd\git.exe" pull >> "%LOG%" 2>&1
call "%APPDATA%\npm\claude.cmd" --chrome -p "Run setup/5_jobs_logged_in.txt now. You are running unattended: if a site needs a password, a verification code or a CAPTCHA, skip that site and list it under login_needed in output/jobs/chrome_inbox/<YYYY-MM-DD>_status.json, then continue. Never apply to a job. Finish with git add output/jobs/chrome_inbox, git commit and git push." --allowedTools "Read" "Write" "Edit" "Glob" "Grep" "Bash(git:*)" "Bash(python:*)" "mcp__claude-in-chrome__*" >> "%LOG%" 2>&1
echo exit code %ERRORLEVEL% >> "%LOG%"
