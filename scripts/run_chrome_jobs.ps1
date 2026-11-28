# Daily unattended Chrome job search (read-only). Registered in Windows Task Scheduler as "Amer Chrome Job Search".
# Opens Chrome on the profile with the Claude extension, then runs Claude Code headless with Claude in Chrome.
$ErrorActionPreference = "Continue"
$repo    = "C:\Users\YUSRY\Documents\amer-new-targets"
$chromeProfile = "Profile 18"   # alsaydhamr77@gmail.com - has the Claude extension
$chrome  = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$logDir  = Join-Path $env:LOCALAPPDATA "amer-chrome-jobs\logs"
New-Item -ItemType Directory -Force $logDir | Out-Null
$log = Join-Path $logDir ("{0:yyyy-MM-dd_HHmm}.log" -f (Get-Date))

# Make sure Chrome is open on the right profile (skips the profile picker).
Start-Process $chrome -ArgumentList "--profile-directory=`"$chromeProfile`"" | Out-Null
Start-Sleep -Seconds 20

Set-Location $repo
git pull --rebase *>> $log
$prompt = "Read setup/6_chrome_jobs_auto.txt (UTF-8, Arabic) and carry it out exactly, start to finish, without asking anyone."
$tools = "mcp__claude-in-chrome,Read,Write,Edit,Glob,Grep,ToolSearch,Skill,Bash(git pull:*),Bash(git add output/jobs/chrome_inbox:*),Bash(git commit:*),Bash(git push:*),Bash(mkdir:*),Bash(python:*),Bash(python3:*)"
& claude -p $prompt --chrome --allowedTools $tools --disallowedTools "Bash(git add -A:*),Bash(git reset:*),Bash(rm:*)" *>> $log
"exit=$LASTEXITCODE" | Out-File -Append -Encoding utf8 $log
