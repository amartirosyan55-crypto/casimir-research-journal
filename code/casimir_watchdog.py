"""
Casimir Research Watchdog — Auto-Wake, Missed-Run Catch-Up & Auto-Push for Windows.

Modes:
  --mode wake     Ensure Antigravity is running (called 5 min before scheduled slots)
                  and auto-push any committed local changes to origin/main.
  --mode catchup  Auto-push any unpushed commits, and check if the most recent
                  scheduled slot (Mon-Thu 9 PM ET daily, Sat 9 PM ET digest,
                  Sun 7 AM ET planning) was missed while the PC was asleep or
                  Antigravity was closed. If missed beyond the 25-min grace period,
                  launch Antigravity if needed and trigger it via agentapi.bat.
  --dry-run       Inspect state and log what would happen without launching or pushing.

Runtime state & logs live in .watchdog/ (gitignored).
"""

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time
from pathlib import Path

try:
    from zoneinfo import ZoneInfo
    ET_TZ = ZoneInfo("America/New_York")
except Exception:
    # Fallback using US Eastern DST rules if tzdata is not installed
    class _EasternTZ(dt.tzinfo):
        def _is_dst(self, d: dt.datetime) -> bool:
            year = d.year
            # 2nd Sunday in March
            mar1 = dt.datetime(year, 3, 1)
            dst_start = mar1 + dt.timedelta(days=(6 - mar1.weekday()) % 7 + 7, hours=2)
            # 1st Sunday in November
            nov1 = dt.datetime(year, 11, 1)
            dst_end = nov1 + dt.timedelta(days=(6 - nov1.weekday()) % 7, hours=2)
            naive = d.replace(tzinfo=None)
            return dst_start <= naive < dst_end

        def utcoffset(self, d):
            return dt.timedelta(hours=-4 if self._is_dst(d) else -5)

        def dst(self, d):
            return dt.timedelta(hours=1 if self._is_dst(d) else 0)

        def tzname(self, d):
            return "EDT" if self._is_dst(d) else "EST"

    ET_TZ = _EasternTZ()


REPO_DIR = Path(r"c:\PROJECTS\Casimir_research")
WATCHDOG_DIR = REPO_DIR / ".watchdog"
STATE_FILE = WATCHDOG_DIR / "state.json"
LOG_FILE = WATCHDOG_DIR / "watchdog.log"

ANTIGRAVITY_EXE = Path(r"C:\Users\amart\AppData\Local\Programs\antigravity\Antigravity.exe")
AGENTAPI_BAT = Path(r"C:\Users\amart\.gemini\antigravity\bin\agentapi.bat")
SIDECARS_DIR = Path(r"C:\Users\amart\.gemini\config\sidecars")
GIT_EXE = Path(r"C:\Program Files\Git\cmd\git.exe")

# Grace period after scheduled time before considering a slot missed (minutes)
GRACE_MINUTES = 25
# Do not backfill slots older than this many hours
MAX_CATCHUP_AGE_HOURS = 36
# Ignore slots earlier than initial watchdog deployment (avoid re-running pre-watchdog history)
EPOCH_FLOOR_ET = dt.datetime(2026, 12, 29, 20, 45, tzinfo=ET_TZ)

CREATE_NO_WINDOW = 0x08000000 if os.name == "nt" else 0


def log(msg: str) -> None:
    WATCHDOG_DIR.mkdir(parents=True, exist_ok=True)
    ts = dt.datetime.now(ET_TZ).strftime("%Y-%m-%d %H:%M:%S %Z")
    line = f"[{ts}] {msg}"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    try:
        print(line)
    except Exception:
        pass


def load_state() -> dict:
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"triggered_slots": {}}


def save_state(state: dict) -> None:
    WATCHDOG_DIR.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def run_quiet(cmd: list[str], cwd: Path | None = None, timeout: int = 60) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        creationflags=CREATE_NO_WINDOW,
    )


def is_process_running(exe_name: str) -> bool:
    proc = run_quiet(["tasklist", "/FI", f"IMAGENAME eq {exe_name}", "/NH"])
    return exe_name.lower() in (proc.stdout or "").lower()


def ensure_antigravity_running(dry_run: bool = False) -> bool:
    if is_process_running("language_server.exe") or is_process_running("Antigravity.exe"):
        return True
    if dry_run:
        log(f"[DRY RUN] Would launch {ANTIGRAVITY_EXE}")
        return True
    if not ANTIGRAVITY_EXE.exists():
        log(f"ERROR: Antigravity executable not found at {ANTIGRAVITY_EXE}")
        return False
    log(f"Launching Antigravity ({ANTIGRAVITY_EXE})...")
    subprocess.Popen(
        [str(ANTIGRAVITY_EXE)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=CREATE_NO_WINDOW,
    )
    # Wait up to 45 seconds for language_server.exe to come up
    for _ in range(15):
        time.sleep(3)
        if is_process_running("language_server.exe"):
            log("Antigravity Language Server is up.")
            time.sleep(4)
            return True
    log("WARNING: Timed out waiting for language_server.exe after launching Antigravity.")
    return False


def auto_push(dry_run: bool = False) -> None:
    git_bin = str(GIT_EXE) if GIT_EXE.exists() else "git"
    if (REPO_DIR / ".git" / "index.lock").exists():
        log("auto_push: .git/index.lock present; skipping this tick.")
        return
    rev = run_quiet([git_bin, "rev-list", "--count", "origin/main..main"], cwd=REPO_DIR)
    if rev.returncode != 0:
        log(f"auto_push: git rev-list failed: {rev.stderr.strip()}")
        return
    ahead = int((rev.stdout or "0").strip() or "0")
    if ahead <= 0:
        log("auto_push: main is synced with origin/main (0 unpushed commits).")
        return
    if dry_run:
        log(f"[DRY RUN] auto_push: would push {ahead} unpushed commit(s) to origin/main.")
        return
    log(f"auto_push: pushing {ahead} unpushed commit(s) to origin/main...")
    res = run_quiet([git_bin, "push", "origin", "main"], cwd=REPO_DIR, timeout=90)
    if res.returncode == 0:
        log("auto_push: push succeeded.")
    else:
        log(f"auto_push: push failed (rc={res.returncode}): {res.stderr.strip()}")


def iso_week_str(d: dt.date) -> str:
    iso = d.isocalendar()
    return f"{iso.year}-W{iso.week:02d}"


def candidate_recent_slots(now_et: dt.datetime) -> list[dict]:
    """Return scheduled slots in the last MAX_CATCHUP_AGE_HOURS that are past GRACE_MINUTES."""
    slots = []
    cutoff_old = now_et - dt.timedelta(hours=MAX_CATCHUP_AGE_HOURS)
    cutoff_new = now_et - dt.timedelta(minutes=GRACE_MINUTES)

    for day_offset in range(-2, 1):
        d = (now_et + dt.timedelta(days=day_offset)).date()
        wd = d.weekday()  # Mon=0 .. Sun=6

        # Mon-Thu 21:00 ET: Daily Research Run
        if wd in (0, 1, 2, 3):
            sched = dt.datetime(d.year, d.month, d.day, 21, 0, tzinfo=ET_TZ)
            if max(cutoff_old, EPOCH_FLOOR_ET) <= sched <= cutoff_new:
                slots.append({
                    "key": f"daily:{d.isoformat()}",
                    "sidecar_id": "casimir-daily-research",
                    "scheduled_et": sched,
                    "title": f"Catch-up Daily Research ({d.isoformat()})",
                    "check": lambda day=d, s=sched: any(
                        p.stat().st_mtime >= s.timestamp() - 600
                        for p in (REPO_DIR / "journal").glob(f"{day.isoformat()}-*.md")
                    ),
                })

        # Saturday 21:00 ET: Weekly Digest
        if wd == 5:
            sched = dt.datetime(d.year, d.month, d.day, 21, 0, tzinfo=ET_TZ)
            if max(cutoff_old, EPOCH_FLOOR_ET) <= sched <= cutoff_new:
                wk = iso_week_str(d)
                slots.append({
                    "key": f"digest:{wk}",
                    "sidecar_id": "casimir-weekly-digest",
                    "scheduled_et": sched,
                    "title": f"Catch-up Weekly Digest ({wk})",
                    "check": lambda w=wk: (REPO_DIR / "weekly" / f"{w}-digest.md").exists(),
                })

        # Sunday 07:00 ET: Weekly Planning Proposal (for upcoming Monday's ISO week)
        if wd == 6:
            sched = dt.datetime(d.year, d.month, d.day, 7, 0, tzinfo=ET_TZ)
            if max(cutoff_old, EPOCH_FLOOR_ET) <= sched <= cutoff_new:
                next_wk = iso_week_str(d + dt.timedelta(days=1))
                slots.append({
                    "key": f"plan:{next_wk}",
                    "sidecar_id": "casimir-weekly-planning",
                    "scheduled_et": sched,
                    "title": f"Catch-up Weekly Plan ({next_wk})",
                    "check": lambda w=next_wk: (REPO_DIR / "weekly" / f"{w}-plan.md").exists(),
                })

    slots.sort(key=lambda s: s["scheduled_et"])
    return slots


def load_sidecar_prompt(sidecar_id: str) -> tuple[str, str]:
    """Read model tier and prompt directly from sidecar.json (single source of truth)."""
    cfg_path = SIDECARS_DIR / sidecar_id / "sidecar.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    args = cfg.get("args", [])
    model = "pro"
    for a in args:
        if isinstance(a, str) and a.startswith("--model="):
            model = a.split("=", 1)[1]
    if "--" in args:
        idx = args.index("--")
        prompt = args[idx + 1]
    else:
        prompt = args[-1]
    return model, prompt


def recent_repo_activity_within(minutes: int = 20) -> bool:
    """Guard against firing while another run is actively writing files."""
    cutoff = time.time() - minutes * 60
    for folder in (REPO_DIR / "journal", REPO_DIR / "weekly"):
        if folder.exists():
            for p in folder.glob("*.md"):
                if p.stat().st_mtime >= cutoff:
                    return True
    return False


def check_missed_runs(dry_run: bool = False) -> None:
    now_et = dt.datetime.now(ET_TZ)
    state = load_state()
    triggered = state.setdefault("triggered_slots", {})
    slots = candidate_recent_slots(now_et)

    if not slots:
        log("catchup: no missed slots in window.")
        return

    for slot in slots:
        key = slot["key"]
        if key in triggered:
            log(f"catchup: slot {key} already triggered at {triggered[key]}; skipping.")
            continue
        if slot["check"]():
            log(f"catchup: slot {key} deliverable already present; OK.")
            continue
        if recent_repo_activity_within(20):
            log(f"catchup: recent journal/weekly file activity detected (<20m); deferring {key}.")
            continue

        log(f"catchup: MISSED slot detected: {key} (scheduled {slot['scheduled_et'].isoformat()}).")
        if not ensure_antigravity_running(dry_run=dry_run):
            return

        model, prompt = load_sidecar_prompt(slot["sidecar_id"])
        cmd = [
            "cmd.exe",
            "/c",
            str(AGENTAPI_BAT),
            "new-conversation",
            f"--model={model}",
            f"--title={slot['title']}",
            "--",
            prompt,
        ]
        if dry_run:
            log(f"[DRY RUN] Would trigger {slot['sidecar_id']} via agentapi (model={model}, title={slot['title']}).")
            continue

        res = run_quiet(cmd, cwd=REPO_DIR, timeout=45)
        if res.returncode == 0:
            triggered[key] = now_et.isoformat()
            save_state(state)
            log(f"catchup: triggered {key} successfully: {(res.stdout or '').strip()[:200]}")
            # Trigger at most one missed slot per tick so runs never overlap
            return
        else:
            log(f"catchup: failed to trigger {key} (rc={res.returncode}): {(res.stderr or res.stdout).strip()[:300]}")
            return


def main() -> None:
    parser = argparse.ArgumentParser(description="Casimir Research Watchdog")
    parser.add_argument("--mode", choices=["wake", "catchup"], required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    log(f"Watchdog start (mode={args.mode}, dry_run={args.dry_run})")
    if args.mode == "wake":
        ensure_antigravity_running(dry_run=args.dry_run)
        auto_push(dry_run=args.dry_run)
    else:
        auto_push(dry_run=args.dry_run)
        check_missed_runs(dry_run=args.dry_run)


if __name__ == "__main__":
    main()
