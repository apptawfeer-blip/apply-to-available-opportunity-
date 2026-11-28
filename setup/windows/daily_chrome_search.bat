@echo off
REM Daily Chrome job search on the user's computer. Thin wrapper: the real runner is scripts\run_chrome_jobs.ps1
REM (opens Chrome on Profile 18, runs Claude Code headless with Claude in Chrome, prompt setup\6_chrome_jobs_auto.txt).
REM Results: output\jobs\chrome_inbox\<date>.json, merged by the 11:00 cloud run. It never applies to jobs.
powershell -NoProfile -ExecutionPolicy Bypass -File "%USERPROFILE%\Documents\amer-new-targets\scripts\run_chrome_jobs.ps1"
