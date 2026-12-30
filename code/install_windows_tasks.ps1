# Registers two Windows Task Scheduler jobs for the Casimir Research Notebook:
#   1. CasimirResearch_PreRunWake    — Wakes PC & ensures Antigravity is open 5 min before scheduled runs
#   2. CasimirResearch_CatchUpAndPush — Runs at logon & every 30 min to auto-push commits and catch up missed runs
#
# Run again anytime to update cleanly (-Force).

$ErrorActionPreference = "Stop"

$pythonw = "C:\Users\amart\AppData\Local\Programs\Python\Python312\pythonw.exe"
$script  = "c:\PROJECTS\Casimir_research\code\casimir_watchdog.py"
$workdir = "c:\PROJECTS\Casimir_research"

if (-not (Test-Path $pythonw)) { throw "pythonw.exe not found at $pythonw" }
if (-not (Test-Path $script))  { throw "Watchdog script not found at $script" }

# 1. Pre-Run Wake & Antigravity Launcher (Mon-Thu & Sat 8:55 PM, Sun 6:55 AM local time)
$wakeAction = New-ScheduledTaskAction `
    -Execute $pythonw `
    -Argument "`"$script`" --mode wake" `
    -WorkingDirectory $workdir

$wakeTriggers = @(
    (New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday, Tuesday, Wednesday, Thursday, Saturday -At "20:55"),
    (New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At "06:55")
)

$wakeSettings = New-ScheduledTaskSettingsSet `
    -WakeToRun `
    -StartWhenAvailable `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -MultipleInstances IgnoreNew `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 5)

Register-ScheduledTask `
    -TaskName "CasimirResearch_PreRunWake" `
    -Description "Wakes PC (when plugged in) and launches Antigravity 5 min before scheduled Casimir research runs." `
    -Action $wakeAction `
    -Trigger $wakeTriggers `
    -Settings $wakeSettings `
    -Force | Out-Null

# 2. Catch-Up & Auto-Push Guard (AtLogOn + every 30 minutes)
$catchupAction = New-ScheduledTaskAction `
    -Execute $pythonw `
    -Argument "`"$script`" --mode catchup" `
    -WorkingDirectory $workdir

$logonTrigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$logonTrigger.Delay = "PT45S"

$repeatTrigger = New-ScheduledTaskTrigger `
    -Once `
    -At (Get-Date).AddMinutes(2) `
    -RepetitionInterval (New-TimeSpan -Minutes 30)

$catchupSettings = New-ScheduledTaskSettingsSet `
    -StartWhenAvailable `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -MultipleInstances IgnoreNew `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 10)

Register-ScheduledTask `
    -TaskName "CasimirResearch_CatchUpAndPush" `
    -Description "Auto-pushes unpushed Casimir research commits to GitHub Pages and triggers missed scheduled runs ASAP." `
    -Action $catchupAction `
    -Trigger @($logonTrigger, $repeatTrigger) `
    -Settings $catchupSettings `
    -Force | Out-Null

Get-ScheduledTask -TaskName "CasimirResearch_*" | Select-Object TaskName, State, @{N='NextRun';E={(Get-ScheduledTaskInfo $_).NextRunTime}} | Format-Table -AutoSize
