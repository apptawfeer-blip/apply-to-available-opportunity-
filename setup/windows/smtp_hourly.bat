@echo off
REM Hourly: send approved messages queued by the cloud (output/outbox/pending) via Gmail SMTP, then read replies/bounces via IMAP.
chcp 65001 >nul
set LOG=%USERPROFILE%\Documents\amer_smtp.log
cd /d "%USERPROFILE%\Documents\amer-new-targets" || exit /b 1
set PATH=%PATH%;C:\Program Files\Git\cmd
set PYTHONIOENCODING=utf-8
echo ===== %DATE% %TIME% ===== >> "%LOG%"
py -3 scripts\smtp_sender.py send >> "%LOG%" 2>&1
py -3 scripts\smtp_sender.py inbox --days 14 >> "%LOG%" 2>&1
