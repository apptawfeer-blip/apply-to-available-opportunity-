@echo off
REM "نقدّم معاً": opens Chrome and an interactive Claude Code session that applies with you to the jobs you marked on the page.
REM Double-click it, keep the window open, and answer Claude's questions there. It never presses the final submit without you.
chcp 65001 >nul
set PATH=%PATH%;C:\Program Files\Git\cmd;%APPDATA%\npm
cd /d "%USERPROFILE%\Documents\amer-new-targets" || (echo Folder not found & pause & exit /b 1)
git pull --rebase --autostash
start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" --profile-directory="Profile 18"
timeout /t 8 >nul
claude --chrome "Read setup/8_web_apply.txt (UTF-8, Arabic) and carry it out with me, step by step."
pause
