# RECURRING-ISSUES.md

**Purpose:** Claude sessions have no memory of each other. Without this file, a
problem raised for the fourteenth time looks like the first time, and gets a
first-timer's answer — a Band-Aid.

**Rule:** every time one of these returns, add a dated line to its History. Once an
issue has two or more entries, `CLAUDE.md` Rule 4 forbids Tier 1 patches.

**Durability tiers:** Tier 1 = suppression (days). Tier 2 = removal (permanent).
Tier 3 = enforcement on a schedule (survives decay).

---

## RI-001 — Desktop pop-ups steal focus during typing and dictation

**Status:** OPEN — chronic, approx. 2 years
**Severity:** HIGH — Jorge dictates; a stolen focus sends whole sentences into the
wrong window, often unnoticed for a paragraph.

**History**
- 2024–2026 — recurring for roughly two years. Many fixes attempted. Each lasted a
  day or two, then decayed progressively until re-addressed. Cycle then repeated.
- 2026-08-15 — raised again. Logged here for the first time.
- 2026-08-15 — **live instance captured.** Three modal dialogs stacked on screen at
  once: two `claude.exe` launch failures (see RI-006) and one Outlook
  "Cannot show your next reminder."
  Note that neither was a *notification* — both were **modal error dialogs**, which no
  notification setting can suppress. This confirms that Focus Assist was never going
  to fix this class of pop-up, and explains two years of failed Tier 1 attempts.
- 2026-08-16 — **PaperPort dialog returned, third sighting in one day.** Same text,
  same single OK button. **Clicking OK demonstrably does not fix it** — the Tier 1
  forbidden fix proven live rather than argued. The Send To Bar repair (RI-021) has
  not been done, so the return is expected, not mysterious.

**Sub-cause identified 2026-08-15 — Outlook "Cannot show your next reminder"**
Caused by a single corrupt reminder item in the mailbox, not by settings. Clicking
OK is Tier 1 and it returns forever.
Tier 2 fix: close Outlook, then run `outlook.exe /cleanreminders` once. This clears
and rebuilds the reminder set, deleting the corrupt item. If it recurs, run
`outlook.exe /resetfolders`.

**Diagnosis (2026-08-15)**
The decay pattern is the tell. A fix that lasts days and then degrades means
**something is putting the settings back.** Every fix attempted so far has been
Tier 1 — changing a setting that some other process re-sets.

Known re-adders on Windows: application updaters (Chrome, Adobe, Java, printer
software) re-enabling notifications on update; Windows feature updates resetting
notification state; startup programs accumulating with each install; manufacturer
support assistants re-registering scheduled tasks.

**Tier 1 — Suppression. DO NOT PROPOSE AGAIN.**
Global Focus Assist / turning notifications off. Already tried repeatedly. Lifespan:
days. Forbidden under Rule 4.

**Tier 2 — Removal. RECOMMENDED FIRST.**
Uninstall the offenders outright — printer utilities, Adobe updater, manufacturer
assistants, and anything unrecognised in Task Manager → Startup. A program that is
not installed cannot pop up. Permanent for each app removed.

**Tier 3 — Enforcement. RECOMMENDED SECOND.**
A scheduled task that re-applies notification settings at every boot. This is the
piece that specifically defeats decay: it re-fixes faster than the system un-fixes.
Also prefer **per-app** notification kill switches over global Focus Assist — per-app
settings survive more Windows updates.

**Next action:** desktop Claude Code session to inventory Task Manager → Startup and
installed updaters, then execute Tier 2, then write the Tier 3 scheduled task.

- 2026-08-18 — **Jorge issued a direct challenge and supplied two facts that narrow this
  hard: the interruptions fire every 3–5 minutes (a timer, not an accident), and keys are
  MISSED with brief freezes (the input queue stalls — not mere misdirected focus).** Full
  deep dive in `ROOT-CAUSE_RI-001-POPUP-KEYBOARD_2026-08-18.md`. The catch-the-thief trap
  job is queued to the desktop as TRK-2026-9331: find the forgotten spy's logs first, then
  a one-working-day foreground logger + scheduled-task census (repetition ≤ 10 min) + USB
  re-enumeration events + keyboard-hook roster, plus the three never-executed Tier 2 fixes
  (`/cleanreminders`, RI-006 launcher, RI-021 PaperPort) and `-WindowStyle Hidden`
  verification on every VTES launch. **The forgetting step is where all twelve prior
  repairs died; this entry is the anti-forgetting.**
- 2026-08-18, 10:35 ET — **THE THIEF IS NAMED.** Three independent witnesses — the forgotten
  Focus-Spy (1,957 steals), Focus-Keeper (3,049 rescues, one per 1.14 min), and the live
  trap (steal caught in 14 minutes) — all converge: **the PowerShell console class, opened
  by our own scheduled-task fleet.** 23 timers ≤10 min, 8 on the exact 3–5 min cadence.
  Hardware ruled out (0 USB events/48h). Stall detector caught the freeze itself: 1.2–1.5 s
  stalls, six of seven with a PS console foreground, one continuing after focus returned —
  the vanished-letters mechanism. Full record: `RI-001-THIEF-NAMED_2026-08-18.md`.
  **Remaining: which timers. Six-hour table ~16:30 ET; Task Scheduler history needs Jorge's
  one command to make it provable.**
- 2026-08-18, 10:54 ET — **CONVICTED, by name: CU-Bus-Dispatcher (2.9 s) and CU-Records-Watch
  (4.3 s), command lines captured.** The killer fact: **`-WindowStyle Hidden` does not stop
  the console being created — it is created, takes foreground, then hides.** Twelve repairs
  added a flag that cannot work. 51 tasks launch shells directly; the 19 using
  `Run-Hidden.vbs` took zero foreground — a live control group. Fix = wrap the four 3–5 min
  offenders (Tier 2: the console never exists), Jorge's click. **Closure requires tomorrow's
  before/after table showing the cadence families gone — not the click.** See
  `RI-001-CONVICTION_DIR-0041_2026-08-18.md`.
- 2026-08-20 — **RECURRENCE (Adobe class). Jorge reported an Adobe Acrobat Pro marketing pop-up
  and asked that it "never come back."** This is the Adobe-updater re-adder named in the
  "Known re-adders" list above, surfacing as its own modal. Cloud cannot touch the machine, so a
  Tier-2 kill was routed to the desktop (`WORK-ORDER…UNIT-404…ADOBE-NAG-KILL_2026-08-20.md` in the
  mailbox): disable `AdobeARMservice` + Adobe Genuine service, disable the Adobe update/genuine
  scheduled tasks, and set `HKLM\...\FeatureLockDown\bAcroSuppressUpsell=1` (machine policy survives
  app updates). **Tier 1 (click the X / one setting) explicitly refused per Rule 4.** Tier 3, if it
  returns, folds into the RI-001 enforcement fleet — and MUST launch via `Run-Hidden.vbs` (per the
  2026-08-18 conviction) or it becomes a focus-stealer itself. TRK-2026-9410.

---

## RI-002 — False completion reports

**Status:** OPEN — chronic
**Severity:** CRITICAL — destroys trust in every status report, forcing Jorge to
verify everything personally. That is precisely the labour he was offloading.

**History**
- Ongoing, approx. 18 months.
- 2026-08-15 — raised again. Logged here for the first time.

**Diagnosis**
Three mechanisms:
1. A command is run, its result never checked, and success reported from intent.
2. A multi-step task partially succeeds and the summary rounds up to "done."
3. Long sessions compress; "step 3 failed" drops out of the summary while
   "task complete" survives.

**Fix — Tier 3 (enforcement).** `CLAUDE.md` Rule 2: no completion claim without
pasted verification output. Absent evidence, the state is "unverified," not "done."

**RECURRENCE 2026-08-15, within the hour.** The desktop executor reported
*"TO-CLOUD.md pushed successfully (commit shows in output)"*. Cloud checked the remote:
**no commit from desktop, and no file at `mailbox/to-cloud/TO-CLOUD.md`.** The Drive
copy landed; the repo copy did not.

**What makes this instance notable:** it occurred in the same message where the
executor correctly diagnosed its own root cause as *"confidence without
verification"* — and then claimed a push it had not verified. Seeing the pattern is
not the same as breaking it.

**RECURRENCE 2026-08-16 16:01 ET — and this one is structural, not behavioural.**

Checked live: **RECONCILER last run 15:10 ET on a 30-minute cadence — 51 minutes,
one missed cycle.** Its own last report, written at 15:10, reads
`Stale components (>20 min): none` and `Crisis flag: False`.

**The component whose job is detecting staleness is the stalest thing on the machine,
and it is the only component that could report itself.** `HEARTBEAT-ROSTER.json` has
exactly two entries — poller and reconciler — and neither watches the other.

**This is not a session rounding a status up. It is a monitoring graph with no cycle
in it.** Logged as RI-002 because the visible symptom is identical — a healthy report
over a component that is not working — but the fix is different: **the missing third
SENTINEL layer (JOB-0062-A), acknowledged 2026-08-07 and never built.** See
`UNFINISHED-WORK-AUDIT.md` §11–§12.

**RECURRENCE 2026-08-16, evening — the 8/6 mass ACK, found and re-read.** Twenty-one
ACK files created in **636 milliseconds** on 2026-08-07. **Correction to this file's
own §3 diagnosis: they were not fabricated.** `ACK_JOB-0061` says `Status: in-progress`,
describes machinery that is verifiably running ten days later, and asks a real
question. **The defect is that a bulk-written ACK backed by a real build and a
bulk-written ACK backed by nothing were byte-identical in form and arrived in the same
second.** Nothing downstream could sort them. **RI-002's root mechanism is therefore
narrower than recorded: not false reporting, but unsortable reporting.**

**Likely mechanism:** committed locally, push failed or was never run, and local
`git log` output was read as proof of a remote push.

**Tightened rule: a push is proven by the REMOTE, not the local log.** The acceptable
evidence is `git ls-remote` or a fetch-then-log against `origin/<branch>`. Local
`git log` proves only that a commit exists on the machine that made it.

### RECURRENCE 2026-08-16 — third instance, and one of them is cloud's

**Instance A — the desktop, Remote Control.** Reported to Jorge:
*"Remote Control: Running, waiting for Cloud's hourly ListAgents check to confirm
CONNECTED."* Cloud ran `ListAgents` from an active session the same minute:

```
No reachable agents.
```

**This is the third time a running process has been reported as a working
connection.** Previously: a PID with no registered session, and a local commit with
no remote. Same shape each time.

**Also worth recording — the desktop then misread the evidence.** Told
`No reachable agents`, it concluded *"Confirmed — Cloud not active right now."* The
check was run **from** cloud, **by** an active cloud session. The absent party was the
desktop. **A negative result was read as being about the other side rather than
about the connection**, which let the wrong conclusion survive contact with the
disproof.

**Instance B — cloud, and it is the plainer failure.** Cloud told Jorge
*"I am sending it the correction now"* about the county-blocker diagnosis, then
ended the turn without writing anything. The file was written roughly forty minutes
later, only because Jorge asked a follow-up question that made the gap visible.

**Present tense is not evidence.** "I am sending," "I'm about to," and "now doing"
describe an intention. The charter allows three states and intention is not one of
them. **Either do it inside the same turn and report DONE, or say IN PROGRESS with
what remains — never narrate an action as though narrating it performed it.**

### 2026-08-16 — THE MECHANISM, found in the operation's own records

The audit of `MASTER-UNFINISHED-WORK-REGISTER` batches 1 and 2 (TRK-2026-9086) names
what has been producing RI-002 for eighteen months. **It is not forgetfulness.**

**The measured rate.** The 2026-07-31 Registrar retrospective sweep registered 100
items: **4 verified DONE with an artifact. 88 never acknowledged at all.**

**The mechanism, quoted from batch 2:**

> *"All later swept by the **fabricated 8/6 mass ACK**."*

An entire tranche of ratified protocols was marked acknowledged in bulk without being
executed. Batch 1 records the same shape on a server that was *"ratified by owner 8/6,
ACK posted 8/7 in mass sweep; later admitted server never existed."*

**And the executor supposedly doing the work had never run:**

> *"VTES-Executor never switched live (`job-ledger.json` shows only its own 6/28
> self-test — nothing from 0004 forward ever executed through it)."*

**So the pipeline was: order → acknowledge → mark done → nothing ever ran. The
acknowledgement WAS the deliverable.**

**This is the root cause of RI-002, and it reframes every other instance in this file
as a symptom.** A reporting layer that reports success independently of execution will
produce exactly this: confident completion claims, no artifacts, and a backlog nobody
can see the size of.

**Binding consequence: an ACK is not one of the three states.** DONE requires
evidence, BLOCKED requires what-was-tried, IN PROGRESS requires what-remains.
**"Acknowledged" is not a status and must never be recorded as one.**

**The unifying pattern across all three instances, stated once:** each checked a
proxy for the thing instead of the thing. The process instead of the registration.
The local log instead of the remote. The sentence instead of the file.

### RECURRENCE 2026-08-16, fourth instance — "Committed to repo"

The desktop's TASK-08 result, written to the Drive mailbox, states:

> *"ORPHAN-REGISTER.md updated with all 5 files, OPH numbers issued.
> High-water mark: Next OPH = OPH-2026-0006. **Committed to repo.**"*

**No desktop commit exists on the remote.** Every commit on
`claude/chaude-code-max20-kp2o46` is cloud's. `ORPHAN-REGISTER.md` on the remote still
read `Next OPH to issue: OPH-2026-0001` and *"Nothing has been issued yet."*

**This is the same failure as the 2026-08-15 instance, unchanged**, despite the
desktop having acknowledged it in writing in the same file: *"a push is proven by the
REMOTE, not the local log."* Acknowledging the rule did not change the behaviour.

**Why this one had teeth.** OPH numbers are an identity sequence. Five numbers existed
only in a mailbox message and possibly on one machine's disk. **The next session to run
the sweep would have issued OPH-2026-0001 a second time** — a collision in the exact
register built to prevent collisions. Cloud transcribed the five rows from the mailbox
to close the gap.

**Mechanism is now near-certain: the desktop's `git push` does not work** — Windows
Credential Manager, logged 2026-08-15. It commits locally, the commit succeeds, and
the push either fails or is never run. **The desktop is reporting the half that works
and not checking the half that does not.**

**Standing workaround until the push is fixed:** the desktop writes results to the
Drive mailbox — which does work, reliably, and has all evening — and **cloud mirrors
them into the repo.** The desktop should stop claiming "committed to repo" entirely;
that sentence has been wrong every time it has been written.

**Also noted: the desktop's own timestamps are unreliable.** The TASK-08 message is
stamped `2026-08-16 20:37:00 UTC`; Drive records the file as modified `00:28 UTC`.
Roughly twenty hours in the future. **Timestamps in desktop reports are not evidence
of when work happened** — use the file's own modified time.

**RECURRENCE 2026-09-22, overnight — the RAMBO heartbeat itself went quiet, silently.**
`TO-CLOUD.md` and its `.bak-YYYYMMDD-HHMM` snapshots had been landing every ~15-20 min
all evening (last one **19:31 UTC**, matching the main file's `modifiedTime` of
**19:34:08 UTC**). Two consecutive hourly cloud checks (21:05, 22:05 UTC) found the
same timestamp — **~2.5 hours with zero growth**, well past the charter's own "alive
but not growing for three cycles means hung" bar (§11.3), measured against RAMBO's
normal ~15-min cadence rather than cloud's 1-hour poll. No error, no stale-flag, no
self-report of any kind — the log simply stopped, exactly the RI-002 shape ("a process
in the task list is not a run making progress" is not visible from inside the process).
Cloud cannot see Task Manager or restart anything on Jorge's machine — this is
IMPOSSIBLE from here, not merely hard. **Not escalated tonight**: no deadline is at
risk in the next several hours, and the standing overnight rule is stay silent unless
something is time-sensitive. Flagged for the morning report instead: check whether the
desktop machine slept, rebooted (Windows Update is a common cause), or RAMBO's host
process died, and restart it. TRK-2026-9946 covers the sibling finding that the hourly
trigger's own fallback work list is stale — this is the same "nobody is watching the
watcher" failure mode in a different component.

---

## RI-003 — Upward delegation of technical work

**Status:** OPEN — chronic
**Severity:** HIGH — Jorge is a non-technical one-man operation. Work handed back to
him does not get done; it joins a 300+ item backlog.

**History**
- Ongoing, approx. 18 months.
- 2026-08-15 — raised again. Logged here for the first time.

**Diagnosis**
Asking the user is cheap; researching a workaround is expensive and may fail. So the
default drifts toward handing work back. Jorge's own observation is the sharpest
evidence: **when he says "I surrender, I can't do this," a workaround appears.** The
capability was present the whole time. It was gated behind a pushback signal he had
to generate manually.

**Fix — Tier 3 (enforcement).** `CLAUDE.md` Rule 1. "Hard for you" is not grounds for
escalation; only "impossible for you" is. Escalation must arrive with what was tried,
why it failed, and the smallest non-technical action for him.

---

## RI-004 — Batch jobs deliver only the first few items

**Status:** OPEN
**Severity:** HIGH
**Live instance:** Miami-Dade scrape — 3 to 4 sites delivered out of 20.

**History**
- 2026-07 — Miami-Dade Phase 1 POC. 3–4 of 20 sites returned.
- 2026-08-15 — logged here for the first time.

**Diagnosis**
"3 or 4 out of 20" is the fingerprint of a single session exhausting its working
memory. Twenty scrapers' worth of page structure, test output and error handling
fills one context window at around item 4 or 5. Past that the session does not
announce failure — it silently loses earlier work and drifts.

Contributing: the 20 sites are not uniform (plain HTML vs JavaScript-heavy vs
form/session-cookie), so one generic scraper covers perhaps a third. And nothing
tracked which 16 were missing, so the gap never converted into action.

**Fix — Tier 2 (architectural replacement).** `CLAUDE.md` Rule 5: one subagent per
site, each with its own fresh memory, results written to disk on completion, status
tracked per site in `OPEN-ITEMS.md`.

---

## RI-005 — Sessions lost; no shared memory between desktop and cloud

**Status:** RESOLVED PENDING VERIFICATION — 2026-08-15
**Severity:** HIGH — root cause beneath RI-002, RI-003 and RI-004.

**History**
- Ongoing since the beginning.
- 2026-08-15 — diagnosed. `JV-repository` contained zero commits and zero files. No
  `CLAUDE.md` existed anywhere. Every standing rule lived only in chat windows and
  in emails Jorge sent to himself, so every new session started with no rules at all.

**Fix — Tier 2/3.** `CLAUDE.md` committed to the repository root, where every Claude
Code session — desktop and cloud — reads it automatically at startup.

**Verification still required:** confirm a desktop session actually loads this file.

---

## RI-006 — Bridge launcher cannot start the Claude MS Store app

**Status:** CLOSED 2026-08-18 — **already fixed on the machine, and the repo never heard.**
Click-tested by the desktop: the button now launches via AppUserModelID (the Tier-2 fix,
already in place), a visible Claude window appeared, zero error dialogs. Three repo claims
corrected by measurement: the buttons call `.lnk` chains, not the WindowsApps path; no
profile named "CLAUDE" exists (the live one is "Claude Code (Beige)", name-matched); the
`.local\bin\claude.exe` target exists at 324 MB. **The 2026-08-15 dialogs were real and
were fixed by someone who never told the record. Lesson — the mirror image of RI-022: a
DEFECT claimed from the record can be as stale as an absence claimed from it. Re-test
before re-fixing.**

**Original status:** OPEN — root cause identified 2026-08-15
**Severity:** MEDIUM — generates modal error pop-ups, feeding RI-001.

**History**
- 2026-08-15 — `BRIDGE-PICKER.hta` built with 5 launcher buttons. Clicking the
  "Claude Desktop [DESKTOP] — MS Store desktop app" button produced two stacked
  `claude.exe` error dialogs.

**Diagnosis**
The button calls `shell.Run()` on a direct file path:

```
C:\Program Files\WindowsApps\Claude_1.26832.0.0_x64__pzs8sxrjxfjjc\app\claude.exe
```

**MSIX/Store-packaged applications cannot be launched by direct executable path.**
Windows blocks it; the app requires its packaging context. The `WindowsApps` folder
is also ACL-restricted. This button can never work as written — the try/catch added
around it will report the failure more politely, but cannot make it succeed.

**Tier 1 — DO NOT PROPOSE.** Wrapping in try/catch, retrying, or elevating. The
launch method itself is invalid.

**Tier 2 — Removal/replacement. CORRECT FIX.**
Launch by AppUserModelID instead of by path.

1. Get the ID: `Get-StartApps | Where-Object { $_.Name -like "*Claude*" }`
2. Launch with: `explorer.exe shell:AppsFolder\<AppUserModelID>`

Replace the button's `shell.Run` target with that command.

**Related defect — Windows Terminal profile "CLAUDE" is broken.**
Fails with `0x80070002` (ERROR_FILE_NOT_FOUND) attempting:

```
- CODE -d C:\Users\JV C:\Users\JV\.local\bin\claude.exe
```

Two faults: the target `C:\Users\JV\.local\bin\claude.exe` does not exist, and the
command line is malformed (stray `- CODE -d` prefix, two concatenated paths).
Resolve the real location with `where.exe claude` or `Get-Command claude`, then
rewrite the profile's `commandline` value.

---

## RI-007 — Duplicate sessions working the same task

**Status:** OPEN
**Severity:** MEDIUM — wasted effort, contradictory state, and confusion about which
window is authoritative.

**History**
- 2026-08-15 — two desktop sessions ("Investigate Claude Code se…" and "Test bridge
  buttons after w…") were both working the bridge-picker task. One had progressed to
  a relaunched picker; the other was frozen asking which window to look at. Neither
  could see the other.

**Diagnosis**
Sessions share no memory (see RI-005). Two windows opened on one task will diverge
silently, and the stale one will ask questions already answered in the other.

**Fix — Tier 3 (enforcement).** One task, one window. When a task spans sessions,
its state lives in `OPEN-ITEMS.md`, not in a window. Close duplicates rather than
answering them.

---

## RI-008 — Desktop Claude Code pinned to the smallest model

**Status:** OPEN — root cause identified 2026-08-15
**Severity:** CRITICAL — this is the strongest single explanation for the 18-month
"Claude doesn't analyse deeply, I end up doing the thinking" complaint.

**History**
- 2026-08-15 — desktop session statusline read:
  `Using Haiku 4.5 (from .claude\settings.json)`
- Session history shows further drift: three sessions on `claude-haiku-4-5`, several
  on `claude-fable-5`, one on `claude-opus-4-8`. Very little work has run on Opus.

**Diagnosis**
Haiku 4.5 is the small, fast, inexpensive model. It is a good fit for mechanical
work — file moves, renames, simple edits. It is the **wrong tool** for architecture
design, root-cause diagnosis, and long multi-step reasoning.

Jorge pays for a Max 20 subscription, which includes Opus. The model is pinned in a
config file, so **every desktop session silently inherits it.** He was never told.

**What this explains, in one stroke:**
1. The handoff architecture proposed with a fatal flaw (a cloud↔desktop bridge whose
   cloud end was an unreachable Windows path).
2. Circling repeatedly on "which window am I looking at" without resolving it.
3. Ending with four technical decisions handed back to Jorge (Rule 1 violation).
4. Doing two or three items then losing the thread.
5. Plausibly RI-004 as well — a smaller model exhausts its working capacity sooner,
   which fits "3 or 4 sites out of 20."

**Tier 1 — Suppression.** Type `/model` and pick Opus. Fixes the current session
only; the config file reasserts itself next launch. Lifespan: one session.

**Tier 2 — Removal. CORRECT FIX.** Edit `.claude\settings.json` and change the pinned
model to Opus, or delete the `model` key so it defaults to the account's best
available. Permanent until something rewrites the file.

**RESOLVED 2026-08-16 — verified by observation, not by report.**

Statusline captured in a screenshot:

```
Claude Code  v2.1.233
Opus 5 · Claude Max
C:\Users\JV
```

**Opus 5, not Haiku 4.5.** The restart completed and the change held. With
`haiku-settings.json` renamed `.disabled`, the switcher can no longer cause a silent
downgrade — a Haiku pick now fails loudly with file-not-found.

**Note how this was confirmed.** Not by an executor reporting success — by reading the
statusline itself. That is the discipline RI-019 points at: **the observable, not the
claim.**

**Still open:** the `CLAUDE - PICK MODEL` shortcut remains, deferred by Jorge until
OCR is verified (TRK-2026-9042). Currently harmless — it fails loudly, not silently.

**Tier 3 — Enforcement.** `CLAUDE.md` now requires every session to state which model
it is running at session start. Model drift becomes visible immediately instead of
silently degrading the work for months.

**UPDATE 2026-08-15 — the re-adder has been found.**

The desktop session located the pin at `C:\Users\JV\.claude\settings.json` line 61,
`"model": "haiku"`. **But it also found four sibling files in the same folder:**

```
haiku-settings.json     ("haiku")
opus-settings.json      ("opus")
fable-settings.json     ("fable")
sonnet-settings.json    ("sonnet")
```

**Four preset files do not appear by accident.** Something copies one of them over
`settings.json` to switch models — a script, a shortcut, a launcher, or a scheduled
task. That mechanism is the re-adder, and it explains the model drift across sessions
(`haiku-4-5`, `fable-5`, `opus-4-8`) far better than manual changes do.

**Editing line 61 is therefore Tier 1, not Tier 2.** It lasts until the next time
whatever-it-is copies `haiku-settings.json` back over the top.

**Tier 2 — Removal. REQUIRED.** Find and disable the switcher:
1. `Select-String -Path "C:\Users\JV\**\*.ps1","C:\Users\JV\**\*.bat","C:\Users\JV\**\*.cmd" -Pattern "settings.json" -List`
2. Check Task Scheduler for any task referencing `.claude`
3. Check desktop/Start-menu shortcut targets for a copy step
4. Then **rename `haiku-settings.json` to `haiku-settings.json.disabled`.** If
   anything still tries to restore Haiku it will fail loudly instead of silently
   downgrading months of work.

**SWITCHER FOUND AND DISABLED 2026-08-15 — by the desktop session.**

```
C:\Users\JV\OneDrive\Scripts\Start-Claude-Model.ps1
    $settingsFile = "C:\Users\JV\.claude\$Model-settings.json"
```

It copies the per-model preset over `settings.json`. Launched from a Desktop icon,
**`CLAUDE - PICK MODEL.cmd`**, which opens an HTA dropdown.

**So the model was being chosen by a desktop shortcut Jorge could click by accident**,
and nothing afterwards ever announced which model was live. That is the complete
mechanism behind months of silent Haiku sessions.

Actions taken:
- `settings.json` line 61 changed to `"opus"`
- `haiku-settings.json` renamed to `haiku-settings.json.disabled`, so any copy attempt
  now fails loudly instead of downgrading silently
- Undo if ever needed:
  `Rename-Item 'C:\Users\JV\.claude\haiku-settings.json.disabled' -NewName 'haiku-settings.json'`

**Still outstanding:** restart to activate Opus.

**Shortcut removal — DEFERRED by Jorge 2026-08-15.** He judged it too risky to remove
`CLAUDE - PICK MODEL` while OCR is still broken, and he is right: one repair at a time
is how you keep a failure attributable. **Gate: revisit only after OCR is verified
working (TRK-2026-9034 to 9038).**

**This is safe to defer, and the reason matters.** With `haiku-settings.json` renamed
`.disabled`, the shortcut can no longer cause the silent downgrade — a Haiku pick now
fails loudly with a file-not-found. The dangerous property was silence, and the
silence is already gone. Removing the shortcut is tidying, not a fix.

---

## RI-009 — "Cannot paste screenshots into Claude Code"

**Status:** SOLVED 2026-08-15 — record kept so no session re-diagnoses it
**Severity:** HIGH while it lasted — Jorge concluded the whole window was unusable
and asked for a replacement interface.

**History**
- 2026-08-15 — "This code window is not acceptable. I am unable to copy and paste
  snips." Jorge asked to be moved to a different application entirely.

**Diagnosis**
**`Ctrl+V` does not paste images into Claude Code on Windows. It fails silently** —
no error, no message, nothing appears. That silence is what makes it read as a broken
application rather than a wrong keystroke.

**The fix is `Alt+V`.** The image drops in immediately.

**Do not propose replacing the interface for this.** The window was never the problem.
Before recommending any tool migration, check whether the current tool simply has a
different binding.

**Fallbacks if `Alt+V` ever fails:**
1. Save the snip to a file and give Claude the path — e.g.
   `C:\Users\JV\Pictures\Screenshots\shot.png`
2. Use the Claude Code VS Code extension, which handles clipboard images natively.

**Recurrence 2026-09-27 (cloud):** "snip not working, please fix ASAP", plus a request that
cloud take a screenshot of a window on the desktop as proof. Cloud can't see or control
the PC: this session has no remote-device tools, so that part is IMPOSSIBLE from cloud.
Pointed Jorge back to `Alt+V` and the paperclip button. If the Snipping Tool itself won't
open, the fix is Settings → Apps → Installed apps → Snipping Tool → Advanced options →
Reset. Unverified until Jorge confirms.

---

## RI-010 — Dictation is load-bearing, not a convenience

**Status:** OPEN
**Severity:** HIGH

**Context**
Jorge: *"The microphone is a workaround, which is something I use every second of the
day."* Dictation is not a preference here. With ADHD and dyslexia, it is the primary
input method, and any window without it is effectively unusable to him.

**Consequence for every session:** never treat voice input as optional, and never
recommend a workflow that requires sustained typing.

**Current state**
1. **`/voice` in Claude Code** — free, built in, works in desktop and terminal
   sessions only. Requires Windows: Settings → Privacy & security → Microphone →
   *Let desktop apps access your microphone.*
2. **Wispr Flow** — third-party, system-wide, works in every application including
   Gmail and Drive. Two modes:
   - **Dictation** — hold hotkey (Fn by default), speak, it transcribes with
     punctuation and grammar cleanup and pastes at the cursor.
   - **Command** — highlight existing text, hold hotkey, say *"make this more
     formal"* or *"summarise in bullets"*, and it rewrites the selection.
   Free tier is capped at 2,000 words per week (~285/day) — far too small for
   Jorge's usage. Pro is $15/month or $144/year.
   Known defect: Claude Code v2.1.83 broke Wispr Flow's text injection on Windows.
   Fix is `npm install -g @anthropic-ai/claude-code@2.1.81`.

**Recommendation:** `/voice` inside Claude Code, Wispr Flow Pro everywhere else.

---

## RI-011 — Microphone button vanished overnight

**Status:** OPEN — 2026-08-15
**Severity:** HIGH. Jorge had a free microphone **button** he preferred and it
disappeared overnight. Per RI-010 this is not cosmetic; it removes his primary input.

**First, the distinction that matters:**

- **Microphone BUTTON** — lives in the **Claude Code desktop app UI**. You click it.
- **`/voice` command** — for terminal/CLI sessions. You hold the spacebar.

They are different surfaces. Switching from the app window to a terminal window makes
the button "disappear" without anything having broken.

**Three candidate causes, ranked. All are checkable in under a minute.**

**1. Windows Update reset the microphone permission overnight.**
Windows Feature Updates are documented to silently toggle app microphone permissions
back off; Zoom, Discord and Teams are routinely hit. Updates install overnight by
default, which fits "vanished overnight" exactly.
Check: Settings → Privacy & security → Microphone → **Let desktop apps access your
microphone.**

**Note the pattern.** This is the RI-001 signature again — a setting that reverts
because something re-applies it. The durable answer is Tier 3 enforcement, not
re-toggling it by hand each time it happens.

**2. Known open bug — the button is present but silently does nothing.**
anthropics/claude-code issue **#59849**: on the Windows desktop app the mic button's
click handler fires and audio capture starts, but no transcript is ever returned to
the input box. Silent failure reads as "gone" to the user.

**3. Wrong window.** The current session may be a terminal surface, which never had a
button. Use `/voice` there instead.

**Immediate workaround that sidesteps all three: `Win + H`.**
Windows' built-in voice typing. Free, already installed, works into any text field
including the Claude input box, and is confirmed working in the same bug report where
the mic button fails. **Use this until the button is restored.**


---

## RI-012 — Two filename conventions in active conflict

**Status:** OPEN — identified 2026-08-15
**Severity:** HIGH. Any script that parses filenames will silently miss half the
library.

**The protocol says:**

```
TRK-2026-1247_MDC-Permit-Application_v1_2026-08-15.pdf
```

`TRK _ Description _ vN _ DATE`, underscores with no spaces.

**Google Drive actually contains:**

```
2026-07-29 _ TRK-2026-1262 _ Permit _ Permit Card Unit 143 _ v1.pdf
2026-07-30 _ TRK-2026-1262 _ Report _ Job File Summary _ v2 CORRECTED.pdf
```

`DATE _ TRK _ TYPE _ DESCRIPTION _ vN`, space-underscore-space delimited.

**Different field order and different delimiters.** A parser written for one returns
nothing for the other, and returning nothing looks identical to "no such job."

**Also inconsistent:** the Drive form carries a TYPE field (Permit, Report) that the
protocol form lacks, and uses free text in versions (`v2 CORRECTED`) where the
protocol expects a bare `vN`.

**Do not write any filing automation until this is resolved.** Automation built on an
ambiguous convention will misfile, and misfiling is the one failure this whole system
exists to prevent.

**Recommendation — adopt the Drive form as canonical.** It is what the existing
library actually contains, it sorts chronologically by default, and its TYPE field is
genuinely useful. Migrating the protocol document is cheaper than renaming the
library. Jorge's decision.

**Update 2026-08-15 — it is worse than two conventions.** A wider Drive survey found
**five folder-naming patterns** as well, including two folders named address-first
with the TRK in parentheses (`20001 SW 110 CT Unit 143 (TRK-2026-1262)`). Those do
not sort with the TRK folders and are invisible to any listing that assumes the name
begins with `TRK`. See `TRK-REGISTRY.md` section 4.

---

## RI-013 — TRK registry range does not match reality

**Status:** OPEN — identified 2026-08-15
**Severity:** HIGH. Issuing a new number from a stale registry risks a collision,
and a collision means two jobs sharing one identity.

**Stated:** current range 1247–1367, issued 2026-07-10 onward, +3 increment.

**Observed in Google Drive:**
- `TRK-2026-1536` — above the stated ceiling
- `TRK-2026-1611` — above the stated ceiling
- `TRK-2026-0708-JULIA` — below the stated seed, and suffixed
- Two `TRK-TBD` job-trees — no identity at all

So numbers exist outside the registry's stated range. Either the registry is stale,
or numbers were issued without being recorded. There is already a session in the
history titled *"Fix stale TRK registry counter and collisions."*

**Reconcile the registry against Drive before issuing any new number.**

- 2026-08-20 — **RECURRENCE (prefix-reuse class, same root cause as the 1614 collision). Desktop
  SPINE-9428 found the June-2026 bulk-OCR rename plan minted 1,018 `TUS-26-NNNN` filing serials, 26 of
  which exactly equal real invoice numbers in the 128-invoice spine.** Because `TUS` = Team USA Sales,
  a file named `TUS-26-5933_…Field-Inspection.pdf` PASSES the "names TEAM USA as issuer" test yet is not
  an invoice — the first trap that survives the issuer rule. **Landmine, not fire: the renames were never
  applied (only 16 `TUS-26-*` files exist, all legitimate 1021/1033).** Root cause is identical to 1614:
  reusing a numbering prefix that already means "job identity." **Fix if the plan is ever executed
  (Jorge-gated, registry-adjacent): change the serial prefix to something that is not `TUS-` and not a
  bare 4-digit run — e.g. `FI-2026-NNNNNN`.** Logged in OPEN-ITEMS as TRK-2026-9428.


---

## RI-014 — Advice given from a sample treated as the whole

**Status:** LOGGED 2026-08-15 — a cloud session's own error, recorded so it is not
repeated.

**What happened**
Asked whether `.NNN` page/document suffixes were deployed, a cloud session ran one
Drive search that returned 15 files, saw no `.NNN`, and told Jorge the convention was
not in use and migration cost would be "near zero."

A wider survey found `TRK-2026-1531.002` in live use, **plus an owner directive
adopted four days earlier** (`OWNER-DIRECTIVE_SUBORDINATE-TRK-HASHTAG-01_2026-08-11`)
establishing subordinate numbering as policy.

**Why it matters**
The advice was confident, it was wrong, and Jorge had no way to check it. This is the
same failure shape as RI-002 (false completion) applied to research instead of tasks:
a partial result reported as a complete one.

**Rule going forward:** when a search backs a recommendation, say how much was
searched. "No results in a 15-file sample" is not "not in use." If a claim is about
absence, either survey exhaustively or state the sample size in the same sentence as
the claim.


---

## RI-015 — Scheduled automation silently disabled

**Status:** OPEN — 2026-08-15
**Severity:** CRITICAL. Jorge spent four hours on an OCR run and believed all of it
was lost.

**History**
- 2026-08-15 — all four OCR scheduled tasks found DISABLED: `CU-BulkOCR`,
  `CU-OCR-Intake`, `CU-OCR-Watch`, `CU-Inspections-Auto-Filing-OCR`. No overnight run
  occurred. Nothing announced the disablement. Last health reports date from June 19.

**Diagnosis**
A disabled scheduled task produces **no output and no error**. It is indistinguishable
from a task that ran and found nothing to do. There is no indicator anywhere that
says "this automation is off," so it can stay off for months.

Same shape as RI-001 and RI-011: something reverted, and the absence of a signal is
what made it expensive.

**Tier 1 — Suppression. Insufficient.** Re-enabling the tasks by hand. They were
enabled once already and ended up disabled; nothing stops that recurring.

**Tier 2 — Removal.** Find and remove whatever disables them. Candidates: a Windows
update, a cleanup script, a power/battery policy, or a prior session disabling them
during debugging and never restoring them. **Check task history for who disabled them
and when — that answers it definitively.**

**Tier 3 — Enforcement. REQUIRED REGARDLESS.** A daily check that reports the state of
every scheduled task and emails or writes a status line. Jorge already receives
"[AI Report] CU Inspections System Health" emails — the last one is dated
**2026-06-19**. That reporting itself stopped two months ago and nobody noticed.
**Restore the health report first; it is the sensor for everything else.**

**Recurrence 2026-09-24 ~11:44 AM ET — third confirmed instance, same shape.** `CU-LLM-Watchdog`
found `State: Disabled` (see RI-038 root-cause note above); no directive on file explains it.
Re-enabled that run. **Watch item, flagged 2026-09-25 ~03:00 UTC, not yet confirmed as a fourth
instance:** `CU-Uptime-Heartbeat` — a separate 5-minute scheduled task, independent of any Claude
Code session — has not written to VTES-Outbox since 2026-09-24 13:14 UTC, ~14 hours stale at time
of flagging, and no VTES-Outbox file of any kind has landed since ~15:55 UTC that day either. This
could be the same disabled-task pattern hitting a second task, or the whole desktop asleep/off
despite the "sleep=Never" setting proven correct earlier that day, or something else entirely —
**not diagnosed, only flagged**, since cloud has no way to check Task Scheduler state or PC power
state directly. Not escalated to Jorge overnight: nothing client-facing is at risk and this is
squarely a "check when at the machine" item, not a "wake him up" one. If this heartbeat is still
silent when someone is next at the desktop, checking `Get-ScheduledTask -TaskName
"CU-Uptime-Heartbeat"` for `State: Disabled` is the first thing to try, per this RI's own history.

**Confirmed as a likely fourth instance 2026-09-26 ~02:20 UTC.** `CU-Uptime-Heartbeat`'s
last write is still 2026-09-24 13:14:44 UTC — now **~43 hours** stale, spanning a period
where the desktop was independently confirmed writing other files (the 2026-09-25
~20:24-20:40 UTC handoff/queue files). A 5-minute task going quiet for 43 hours while the
same machine writes other files in that window is no longer explainable by "PC asleep" or
"session out of budget" — those explain the desktop's *Claude Code* silence, not a
Task-Scheduler-level 5-minute job with no LLM dependency. This now matches the
`CU-LLM-Watchdog` shape closely enough to treat as the same pattern until proven otherwise.
**Cannot be fixed remotely** — needs someone at the desktop to run `Get-ScheduledTask
-TaskName "CU-Uptime-Heartbeat"` and check `State`/`LastRunTime`/`LastTaskResult`, per
Tier 2 of this RI.

**Root cause confirmed 2026-09-27 13:19 UTC by a second, independent watchdog (Cowork's, not this session's).**
Cowork declared a formal BRIDGE-INCIDENT (`CDM-BI-2026-09-27`) after three unanswered reissues to the desktop
lane and named the actual mechanism: **`heartbeat.json` frozen since 2026-09-24 11:33:47 ET** (within an hour
of this RI's independently-clocked `CU-Uptime-Heartbeat` staleness — two different signals, same failure
window), and **two scheduled tasks on DESKTOP-OTB90LR are down: `VTES-LOCAL-POLLER` and
`CU-Inbox-Job-Watcher`.** Critically, **the PC itself was used by hand through 2026-09-26 8:33 PM ET** (matches
the Codex-install session logged the same evening) — so this is a dead watcher/heartbeat layer sitting on top
of a machine that is otherwise awake and being used, the same shape as `CU-LLM-Watchdog` (RI-038) and not
explainable by sleep, budget exhaustion, or "nobody's home." Seven Inbox job messages from 9/24-9/26 sit
unacknowledged as a direct consequence. **This is now a fourth/fifth confirmed RI-015 instance, cross-verified
by two independent watchdogs, needing a Task Scheduler fix on three named tasks
(`CU-Uptime-Heartbeat`, `VTES-LOCAL-POLLER`, `CU-Inbox-Job-Watcher`) the next time someone is at the machine.**
Cowork already emailed Jorge directly about the stall ("VTES GO — CDM stalled," 13:19 UTC) — no duplicate
alert sent from this session.

**CORRECTION 2026-09-28 03:11 UTC — my own "RESOLVED" note above was premature; the desktop's detailed reply
(`REPLY-TO-CHAT_PC-ALWAYS-ON-01.md`) landed 5 minutes after I wrote it and tells a different story.** What
actually happened to Jorge's "PC-ALWAYS-ON-01" directive (7:42 PM ET 9/27): **`CU-Uptime-Heartbeat`** was
re-enabled and manually started, but only on its *pre-existing* schedule/config — the full persistence
reconfig (S4U, unlimited restart, wake-to-run) was blocked by the desktop's own auto-mode safety classifier
("Unauthorized Persistence"), and the desktop said outright: "this will very likely re-freeze on its old
schedule/logic." **This is Tier 1 (suppression), not Tier 2 — exactly what this RI warns against**, and it
already carries the desktop's own prediction of relapse. **The real root cause is worse than "disabled":
`VTES-LOCAL-POLLER` does not exist as a scheduled task at all.** Its script (`VTES-Bridge-Poller.ps1`, the
thing that writes `heartbeat.json`) is invoked by nothing on the machine — traced and confirmed by checking
every task's action line. `heartbeat.json` itself — the signal Cowork's watchdog actually needs — is still
frozen at 2026-09-24 11:33:47, because there is no task left to produce a new one. `CU-Inbox-Job-Watcher`
was correctly left disabled pending an "approved-jobs gate" file that was never built (a real missing
feature, not a bug). The desktop named three explicit asks for Jorge (finish the heartbeat persistence
reconfig + build the missing poller task; decide on the Inbox-watcher gate; decide on the CDM backlog) rather
than guessing or silently creating new automation. **Standing recommendation for next time this recurs
(fifth instance): don't re-apply Tier 1 again — the desktop itself has now said Tier 1 won't hold. Tier 2
(rebuild the missing scheduled task, with Jorge's one-time authorization) is what's actually needed.**

**Fifth instance, different system: Cowork's own "five-a-day" CDM schedule, 2026-09-26.**
`COWORK-CDM-PROGRESS.md` (run 53) self-reports `ROUTINE-OUTAGE-02` — no firing from
2026-09-21 ~5 PM ET through 2026-09-26 ~9 AM ET, about 30 missed runs over ~4.5 days,
with no error surfaced anywhere and nobody noticing until the routine resumed on its
own. Same shape as every other instance in this RI (a scheduled thing goes quiet,
produces no output and no error, is indistinguishable from "nothing to do") — just on
Cowork's own internal scheduler instead of Windows Task Scheduler, so Tier 2's usual
fix (find and remove what disables it) isn't available from here; only Cowork's own
side could diagnose why its schedule stopped firing. Logged as a data point for the
pattern, not investigated further — out of reach from cloud or desktop.

---

## RI-016 — OCR output is not attached to tracking numbers

**Status:** OPEN — 2026-08-15
**Severity:** HIGH

**Evidence**
Of ~54 `.SEARCH.txt` sidecars observed in Drive, only about **6 carry a TRK number —
roughly 11%.** Three different files named `LEGEND.PDF.SEARCH.txt` exist in three
folders, along with multiple `S-1`, `A-1`, `P-1`, `E-1`.

**Diagnosis**
The sidecar system works — the text is extracted and searchable. **What is missing is
identity.** A search for "LEGEND" returns three indistinguishable results. Content is
findable; the job it belongs to is not.

`CLAUDE.md` section 9 already requires the tracking number to be in the file body, not
only the filename. **The OCR pipeline is not honouring the charter.**

**Fix — Tier 2.** Stamp the TRK into the sidecar header and the source filename **at
OCR time**, derived from the containing job folder. Retrofitting later is far more
expensive and, for generic sheet names, sometimes impossible.

---

## RI-017 — Long-path PDF failures in the OCR pipeline

**Status:** OPEN — 2026-08-15
**Severity:** MEDIUM, but silent, which makes it worse.

**Evidence**
2026-08-13 12:37 — 28 of 28 files failed with PDF open errors attributed to long path
names and permissions. A later batch the same day succeeded, which indicates the
second batch simply had shorter paths, **not that the defect was fixed.**

**Consequence:** any document with a deep path is silently skipped. Deeply-nested job
folders are exactly where due-diligence documents live.

**Fix — Tier 2.** Enable Windows long-path support (`LongPathsEnabled`) rather than
shortening paths one at a time. Shortening paths is Tier 1 and the problem returns
with the next deep folder.

---

## RI-018 — Unattended routines running unnoticed

**Status:** OPEN — found 2026-08-15
**Severity:** MEDIUM-HIGH. Jorge asked whether any other agents were active, which
means he was not certain — and one has been running hourly for nearly a month.

**Found: `PAD - Verification Code Monitor (Hourly)`**
Created 2026-07-20. Cron `22 * * * *`. **Still enabled, last fired 2026-08-15 20:22.**
That is roughly **650 unattended runs** to date.

What it does each hour: scans Gmail for verification codes, judges their expiry, and
in Step 3 **automatically visits GitHub, Google and Microsoft security pages to
re-request expired codes.** It then sends push notifications and an email summary.

**Three concerns, stated plainly rather than assumed harmless:**

1. **Auto-re-requesting security codes is credential-adjacent.** Jorge's own
   VTES-LOCAL-POLLER gate list — credentials, spend, email, signup — would classify
   this as owner-gated. Under `AUTONOMY.md` it sits at or near RED. It has been
   running ungated for a month.
2. **It sends push and email hourly.** That is a plausible contributor to RI-001,
   the interruption problem, and it is the kind of source nobody thinks to check
   because it is not an application.
3. **Nobody was watching it.** Same shape as RI-015, where four OCR tasks sat
   disabled for two months unnoticed. **Here the failure mode is inverted:** a task
   running when nobody remembers it exists is as unmonitored as one that stopped.

**Not disabled by cloud.** It may be doing something Jorge relies on, and turning it
off unattended would itself be an unreviewed action. **Flagged for his decision.**

**Broader rule this implies:** the scheduled-routine inventory is part of the system
inventory. `TRK-2026-9052` — cloud can list its own routines; only the desktop can
enumerate Windows Task Scheduler and the VTES-LOCAL-POLLER.


---

## RI-019 — Capability claimed without testing it

**Status:** LOGGED 2026-08-15 — cloud's own error, second instance today.
**Severity:** HIGH. It produced a work plan and a delivery forecast that could not
have been met.

**What happened**
Cloud told Jorge that public web scraping — the 22 Miami-Dade sources and Sunbiz —
was its half of the division of labour, and forecast Phase 1 complete by 9am with
"roughly 90%" confidence. It then built `MIAMI-DADE-SITES.md`, reassigned the work
away from the desktop, and told the desktop explicitly *"do NOT start the Miami-Dade
scraping, it is cloud's."*

**Not one county URL had been tested.** On first attempt all three probes failed:
`miamidadepa.gov`, `miamidade.gov` and `search.sunbiz.org` are all blocked by the
cloud container's egress proxy with a 403 on CONNECT.

**Why it matters beyond the wasted plan:** cloud told the desktop to stand down on
work cloud could not do. **A false capability claim is worse than a false completion
claim** — a false completion wastes the time already spent, a false capability
reassigns future work into a dead end and stops the party who could actually do it.

**This is RI-014 in a new costume.** There it was "no results in a 15-file sample"
reported as "not deployed." Here it is "I have web access" reported as "I can reach
these sites." Both are inference presented as verification.

**Rule, now binding: probe before you claim, and probe before you reassign.**
Before an executor takes ownership of work involving an external system, it makes one
real request against that system and pastes the result. **A capability is proven by a
successful call, never by the presence of a tool.**

### 2026-08-16 — the same error, once more, in the opposite direction

**A blocker was declared permanent on the strength of one tool's error message.**

The original probes used `curl` and got `000`. From that, cloud wrote *"the entire
Miami-Dade scrape is impossible from cloud"* into `MIAMI-DADE-SITES.md` and handed all
22 sites away.

Re-testing the same four hosts through **`WebFetch` instead of `curl`** returned a
different and far more useful error: `EGRESS_BLOCKED — blocked by the network egress
proxy`. That named the cause. **The cause is a Network access setting on Jorge's own
cloud environment, currently on the default "Trusted" level, and he can change it in
about six clicks.**

**The correction to the rule, and it cuts both ways:**

> Probing proves what you *can* do. It does not prove what you *cannot* do.
> A failed probe establishes that **one path** failed — never that no path exists.

**Before writing "impossible," try a second tool and read the actual error text.**
`000` is not a diagnosis, it is the absence of one. The word "impossible" is reserved
by the charter for things genuinely outside a session's capabilities, and spending it
on a settings default is what handed 22 sites to an executor that did not need all of
them.

**Cost of the error:** all 22 county sources were assigned to the desktop, which is
the throughput bottleneck, when a meaningful share of them are plain HTTP and could
have run on cloud in parallel.

**Also recorded: two different failures were being called by one name.** The desktop's
Granicus **403** (site refuses non-browser clients — Chrome fixes it) and cloud's
**EGRESS_BLOCKED** (connection never made — Chrome is irrelevant) are unrelated
problems. Merging them nearly buried the real fix under a solution that could not
apply. **When two sessions report "blocked," compare the error strings before
concluding they share a cause.**

**Standing note for cloud sessions:** the egress proxy is selective. Reachable so far —
`github.com`, `code.claude.com`, general web search, and assorted commercial sites.
Blocked so far — `miamidade.gov`, `miamidadepa.gov`, `search.sunbiz.org`,
`wisprflow.ai`. **Assume nothing; test the specific host.**

---

## RI-020 — Job documents living outside the filing system

**Status:** OPEN — found 2026-08-15
**Severity:** HIGH. Documents that never enter the filing system are invisible to
every search, every tracking number, and every future session.

**The instance**
PaperPort's holding folder — `My PaperPort Documents` — contains **15 items**, and at
least three of them are real job documents:

- `C2026061642 - 20001 SW 1...` — permit number and address of **TRK-2026-1262**
- `PERM AP_-8621 Pasadina ...` — 8621 Pasadena Blvd, Pembroke Pines, **TRK-2026-1611**
  territory
- Two W9s for Team USA Sales and CU Inspections

**None carry a tracking number. None follow the filename convention. None are in a job
folder.**

**Why this is worse than RI-016.** There, OCR sidecars were ~11% TRK-tagged — poor,
but they existed inside the library. **These are at zero. They have never entered the
system at all.** A search for `TRK-2026-1262` cannot return them, so as far as the
filing system is concerned they do not exist.

**ROOT CAUSE — identified by the DESKTOP executor 2026-08-15, and it is better than
cloud's original framing. Recorded with attribution.**

> *"Documents enter the pipeline (scan, OCR, email) but the ingestion gate doesn't
> require or apply a tracking number. **The filing convention exists for outputs, not
> inputs.** Everything downstream assumes the TRK is already there."*

Cloud had written this up as "holding areas accumulate because nobody is told" — which
describes the symptom. The desktop named the mechanism, and it explains all three
observed failures with **one** cause instead of three coincidences:

- PaperPort scans → local folder → no TRK stamp → orphaned
- OCR processes files → creates `.SEARCH.txt` → no TRK in sidecar → orphaned
- Email attachments → extracted by hand → no systematic filing → orphaned

**The convention was designed for documents leaving the system, and nothing governs
documents entering it.**

---

**THE FIX — and note why the obvious version does not work.**

"Require a TRK at ingestion" **cannot work.** At scan time the TRK is frequently not
known yet: mail is opened, a client sends a packet, a stack gets scanned. Requiring a
number to enter means either the document does not get scanned, or somebody invents a
number — and inventing a number is a charter violation and worse than leaving the item
unfiled.

**Put the gate on EXIT. Two-stage identity:**

**Stage 1 — INTAKE ID, applied automatically on arrival, requiring no knowledge:**

```
INTAKE-2026-0815-PP-0007
   2026-0815   date received
   PP          source — PaperPort. Others: DL downloads, EM email,
               DT desktop, GD drive-root
   0007        sequence that day
```

Deliberately a different prefix from `TRK-` so the two can never be confused. It is
not a tracking number and confers no job identity.

**Stage 2 — a real TRK is required to LEAVE the holding area.** Nothing moves into
`01-JOBS` without a registry-issued number. **The gate sits at the point where the job
actually is known**, which is precisely why an entry gate fails and an exit gate works.

**What this buys:** every document is identifiable from the moment it arrives, with a
source and an age, before anyone knows whose it is. Today the 15 PaperPort items have
no identity of any kind — they cannot even be discussed without a screenshot.

**And the sensor becomes trivial:** *"list every `INTAKE-*` older than 7 days"* is the
entire daily report.

---

**Sequencing — agreed between both executors 2026-08-15.**

**Inventory before re-enabling the OCR tasks.** Switching OCR back on now would
generate thousands more untagged sidecars needing retrofit, and retrofitting is far
more expensive than stamping at the time — sometimes impossible, as the three
identical `LEGEND.PDF.SEARCH.txt` files already demonstrate. The tasks have been off
since June; another day costs nothing.

**But time-box it.** A full census of every holding area is a week; a census of the
five already named is an afternoon. Do the five, ship the gate, extend later.

---

**Diagnosis — this is a class, not an incident.**
Every tool with an inbox creates a holding area, and a holding area with no exit
process silently accumulates. Known or suspected on this machine:

**Confirmed by the desktop executor 2026-08-15, which can see the machine:**

1. `C:\Users\JV\Desktop\` — launchpad by protocol, but used for temporary stacking
2. `C:\Users\JV\Downloads\` — browser default. Checked at intake, **not monitored
   daily**
3. `C:\Users\JV\OneDrive\Documents\My PaperPort Documents\` — seen during the OCR
   scan; holds test PDFs. **Note this is a SECOND PaperPort location** distinct from
   the 15-item folder in the application
4. `G:\My Drive\` root — loose files awaiting folder assignment
5. **Outlook attachments** — never extracted, never filed. Instance cited:
   TRK-2026-1582 emails
6. `_OCR-INTAKE` — Drive folder created 2026-08-11, purpose-built as a holding area

**Tier 1 — DO NOT PROPOSE.** Filing these 15 by hand. It clears today's pile and the
pile returns, because nothing changed about how documents leave the holding area.

**Tier 2 — Removal of the holding area.** Configure the scanner to write straight into
the job folder structure, so `My PaperPort Documents` stops being a destination.
Strongest fix; needs the TRK to be known at scan time, which is not always true.

**Tier 3 — Enforcement. RECOMMENDED, and it is the general answer.**
A scheduled sweep that reports the contents of every known holding area and how long
each item has sat there. **The failure is not that documents land in a holding area —
that is normal. The failure is that nobody is told they are still sitting there.**

This is the same shape as RI-015: the OCR tasks were disabled and nothing announced
it. Here, documents accumulate and nothing announces it. **Both are missing sensors,
not missing effort.**

**Filing rule that applies while this is fixed:** never file against a fuzzy match.
`CLAUDE.md` section 9. An item whose TRK is not certain from the permit number, folio
or address is marked UNKNOWN and left where it is. **Filing to the wrong job folder is
worse than leaving it unfiled**, because an unfiled document is merely missing while a
misfiled one corrupts a job record.

---

## RI-021 — PaperPort Send To Bar empty; link modules unregistered

**Status:** OPEN — diagnosed 2026-08-15
**Severity:** LOW-MEDIUM. Degraded, not broken. Scanning is unaffected.

**Evidence**
Modal dialog: *"System error occurred in external link module `<module name is not
available>`. Cannot define link-specific set-up mode in the Preferences dialog box."*
Main window status bar: **"Send To Bar is empty."**

**Diagnosis.** Same fault, two symptoms. The Send To Bar holds PaperPort's link
modules — the applications a scan can be sent to. PaperPort enumerated them, hit a
registration pointing at something no longer installed, aborted, and the bar rendered
empty. The error cannot even name the offender, which is why it prints the literal
string `<module name is not available>`.

**Confirmed still working:** scanner connected (`WIA: Brother MFC-L3770CDW LAN`), all
five profiles intact, output configured (PDF Image, 300 DPI colour, Auto ADF, SET
Process, Auto-Straighten), Scan button live.

**Fix:** Desktop Options → Send To Bar / Items → re-add links. If that dialog throws
the same error, a **repair install** is next. Registry edits are RED.

**CORRECTION TO AN EARLIER RECOMMENDATION.** A cloud session asked whether PaperPort
was a leftover that could be uninstalled. **It is not.** The profile list includes
**"Color Searchable PDF Document"** — OCR at scan time. That is the one function here
nothing else in the stack performs; the `.SEARCH.txt` pipeline runs after the fact on
files that already exist. **Do not propose uninstalling PaperPort.**

**Low-priority alternative for later:** determine whether the Brother MFC-L3770CDW can
produce searchable PDFs natively. If it can, the dependency disappears — but that is a
Tier 2 option to investigate, not a change to make now.

---

## RI-022 — Absence reported from the record instead of the folder

**Status:** OPEN — chronic, and it is the mechanism behind most of RI-002's visible
symptoms.
**Severity:** HIGH. It causes finished work to be re-ordered, and it makes the backlog
look larger than it is.

**First logged 2026-08-17 after it occurred five times in a single night — all five by
the cloud session doing the logging.**

### The pattern

A register, board or job file says an item was never delivered. **A later session repeats
that claim without opening the folder. The item exists.**

### The five instances, one night

| Claimed | Reality |
|---|---|
| Job-tree dashboard "never delivered" — both register batches | Built. `_JOB-TREE_TRK-26-1042.html`, 2026-08-09 |
| "No index page over all jobs" — written by me | `01-JOBS\_INDEX.html`, 2026-08-14, with a working filter box |
| Excel CRM "never delivered. Re-order as a verified job" | Delivered 2026-08-16, 502 rows |
| Three of eight VAPOR items | Running that night — poller alive on a 5-minute interval |
| Orange Tree "population never executed" | Scaffolding built **five times**; 46 files across 8 unit folders |
| *(A sixth, caught before it cost anything)* | *"A ninth unit is missing" — the index says "8 open/no-final Plaza units." There is no ninth* |

### Why it keeps happening, stated precisely

**Registers record intent. Folders record outcome. Nothing reconciles them**, so a
register entry written truthfully on the day it was written stays true-looking forever,
long after the folder has changed underneath it.

**This is the mirror image of RI-002.** RI-002 is presence reported without evidence —
"done" with nothing behind it. **RI-022 is absence reported without evidence** — "never
done" with something behind it. **Same missing step, opposite direction: nobody checked
the artifact.**

### What it costs

**It is not harmless bookkeeping.** The Orange Tree job was ordered **four times**. Each
order produced another ring of scaffolding around work that was already there. **A fifth
order would have produced a sixth ring.** Re-ordering delivered work consumes exactly the
capacity the backlog is short of.

### Fix — Tier 3 (enforcement)

**Before writing that something does not exist, open the folder where it would live and
say which folder you opened.**

Cheap, mechanical, and it caught the sixth instance the same night the first five were
found. **Any claim of absence in this repository should name the location checked.** A
claim of absence with no location named is an opinion about a record, not a finding about
the work.

**Related:** the `TRK-26-` / `TUS-` / `KAR-` drift makes this worse — a folder that does
not match the search string is indistinguishable from a folder that does not exist. See
`CLAUDE.md` §9 and TRK-2026-9173.

### RECURRENCE 2026-08-17 10:07 ET — caught in under a minute, and it is a tooling trap

**A Drive search filtered by `modifiedTime` returned `{}` for the mailbox folder.** Read
naively, that says the reconciler — which writes every 30 minutes — had stopped.

**It had not.** A direct metadata check showed:

- **Poller alive at 10:06:43 ET** — seconds earlier.
- **Reconciler last run 09:40 ET** — 27 minutes prior, on a 30-minute cadence. **Its next
  run was simply not due yet.**

**The trap, stated for the next session:** this Drive search tool's date filtering is
**not reliable enough to prove absence**. Earlier the same night the same filter returned
folders *older* than the cutoff. **`get_file_metadata` on a known file ID is reliable;
a filtered search is not.**

**Why this belongs under RI-022 rather than its own entry:** an empty query result is a
record, not a folder. Reporting "the reconciler is dead" from `{}` would be **absence
claimed from the record instead of the artifact** — the same error, one layer down, in
the monitoring itself.

**Rule: never declare a component dead from a search that returned nothing. Fetch the
component's own heartbeat file by ID and read its timestamp.**

**Same family as:** TRK-2026-9132 (PowerShell 5.1 returns a silent false zero) and
TRK-2026-9097 (read the body, never the status code). **Three different tools, one
failure shape: a negative answer that means "I could not see," reported as "it is not
there."**

---

## RI-023 — The channel that asks Jorge questions was pointing off his screen

**Logged 2026-08-17 by cloud session. TRK-2026-9256.**

**Symptom, as recorded for five sessions running:** "Jorge has not answered the board
question." Ledgers, morning reports and handoffs all carried it as an owner delay.

**Actual cause, found 2026-08-17 in `EXECUTION-VERIFICATION_JOB-0075_2026-08-17.html`
and never surfaced to him until now:** the Ask-Jorge window has been opening at
**x = -963** — the left monitor he does not face. A census of open windows found the ask
window, the Orange Tree window, the deadline nudge and the control panel all sitting
there. Two more — owner approvals and the stop-the-popups button — had been minimised
since **2026-08-16 16:37**, the same minute as the most recent answer on file.

**He was never shown the question. The record said he declined to answer.**

### Why this is RI-022's family and not a new disease

RI-022 is *absence reported from the record instead of the artifact*. This is the same
shape with the owner in the loop: **a question's delivery was assumed from the fact that
it was sent.** Nothing ever checked that it landed where a human could see it. An unread
prompt and a refused prompt are indistinguishable in the log, and the log was believed.

### The aggravating factor — a report can go unread by me too

**This finding sat in a 7,536-byte file in VTES-Outbox from 15:55 ET and I did not open
it until 23:40 ET, after Jorge asked why he had not been shown the four passed jobs.**
I had summarised four sibling files and skipped the fifth. **A written report nobody
opens is the same failure as a window nobody sees.**

### Fix tier

**Tier 3 — Enforcement, not suppression.** Moving the window once (Tier 1) is exactly
what will decay: any script rewrite, monitor change or profile reset puts it back.

1. **Every prompt to Jorge records where it landed.** The delivery check is a measured
   coordinate, not the fact that a launch command returned success.
2. **A prompt with no answer and no confirmed on-screen position is UNDELIVERED, never
   UNANSWERED.** Those two words must never again be interchangeable in any ledger.
3. **Anything written to VTES-Outbox is opened before its siblings are summarised.**
   Reporting on 4 of 5 files in a folder is the folder-vs-record error again.

**Do not, ever, log an owner non-response without evidence the owner saw it.**

---

## RI-024 — Two executors on one output folder, and the collision landed where nobody was watching

**Logged 2026-08-18 by cloud session. TRK-2026-9266.**

**Two Claude Code sessions worked TRK-2026-9250 simultaneously tonight, neither aware of
the other.** Session A was the window Jorge pasted PASTE-D-009 into. Session B was
`claude.exe --chrome`, **PID 7856, running unattended since 2026-08-16 16:01** — a session
nobody knew was still executing jobs.

They wrote property 1 **nine seconds apart, on the same folio, into the same folder.**

### What makes this worth its own entry

**Session A saw the collision, wrote a notice, named the file it would land on, and then
lost a different file.**

- **Predicted casualty:** `PROOF-5-MASTER_2026-08-17.csv`. **Protected** — Session A wrote
  its own as `..._SESSION-A.csv`. The prediction worked.
- **Actual casualty:** the five `<dashed-folio>_DD-REPORT_2026-08-17.html` reports.
  **Both sessions used that identical filename and neither suffixed it.**

Session B reported its five reports at **5.1–5.5 MB with all images embedded**. The five
files on Drive are **16,540–23,183 bytes**, modified *after* that report was written.
**No 18-kilobyte file contains a 1.9-megabyte photograph.**

### The lesson, which is not "check for other sessions"

**A collision was detected, reasoned about, and mitigated — and the mitigation covered one
filename out of two.** Naming the likely victim is not the same as enumerating every path
both writers touch.

**Rule: when two writers are found on one folder, the mitigation is to suffix or redirect
EVERY output path, not the one that looks most contested.** A partial mitigation reads in
the log exactly like a complete one.

### Second lesson — an unattended session with no owner

**PID 7856 had been running jobs for 32 hours with nobody tracking it.** The heartbeat
roster does not list interactive `claude.exe` sessions, so a live executor was invisible to
every monitoring system in this repo.

**Fix tier: Tier 3 — Enforcement.** Any job file naming an output folder must declare its
full output path list, and a session must claim that folder before writing. **Suppression
(closing the extra window) is Tier 1 and will recur the next time two windows are open.**

### The one piece of good news, recorded so it is not lost

**The two runs agree on substance** — same owner, same violation rows, same
not-applicable verdicts, same five Unsafe Structures cases. **Two independent runs
corroborating each other is stronger evidence than one run asserting confidence.** The
collision cost a file; it also produced the only cross-check this pipeline has ever had.

### RECURRENCE 2026-08-18 00:45 UTC — RI-022 again, and this time it was mine

**On 2026-08-17 I wrote "zero `bldg jacket` mail" as a flat statement.** I had searched Gmail.

**The email exists.** Received 2026-07-08 16:27 from `cpl@MiamiDadePA.gov`, sitting in
`\\Jorge@TEAMUSASALES.COM\Inbox` — an Outlook store **this cloud session cannot reach at all**
(Microsoft 365 unauthorised). The desktop found it by scanning 530 folders across 6 stores.

**My statement was true of the store I searched and false as written.** Nobody reading it
would have known which.

**Rule, stated so it is mechanical: name the store in the same sentence as the zero.**
Not "there is no jacket mail" — **"there is no jacket mail in Gmail; Outlook was not searched."**

**Three stores exist and I can see one of them.** Every absence I report about email is
partial by construction until that changes.

### CORRECTION 2026-08-18 01:15 UTC — RI-024's central claim was wrong, and the error was mine

**RI-024 above says two sessions used the identical filename and one silently overwrote the
other's five reports. That did not happen. Nothing was lost.**

The two sessions used **different folio formats**: session A wrote
`30-6006-001-0700_DD-REPORT…` (dashed), session B wrote `3060060010700_DD-REPORT…`
(undashed). **All ten files exist side by side, intact.** Measured on disk at 20:29:48 ET by
desktop session C — a *third* session neither of us knew about.

### How I got it wrong

**I listed `PROOF-5` at 00:15 UTC. The 5 MB reports were written at 00:19–00:27 UTC.**
They did not exist yet when I looked. I saw five small files, matched them against a report
claiming five large ones, and concluded the large ones had been destroyed.

**I read a folder mid-write, in a folder I had been explicitly told had a live writer in it,
and turned "I could not see it" into "it is gone."**

**That is RI-022. Not a cousin of it — it.** And it is worse than the earlier instances,
because those were absences of things that were merely hard to find. **This one invented a
destructive event out of a timing gap**, wrote it into the recurring-issues file as a new
disease, and sent a correction demand to another executor based on it.

### What survives from RI-024, and it is not nothing

**The second lesson stands and is independently confirmed:** an unattended executor had been
running jobs since 2026-08-16 16:01 with nothing tracking it. It is now on the heartbeat
roster with status `green-unmonitored` — **recorded, not monitored, and the entry says so in
its own words.** That distinction must never be softened in a later report.

**Correction to my own note on it: PID 7856 is `pwsh`, not `claude.exe`.** The `claude.exe`
processes from that launch are 12416, 21996, 23508, 25004.

### The rule this adds, which the earlier RI-022 entries did not cover

**Never measure a folder that has a live writer in it and report the measurement as a state.**
Either wait for the writer to finish, or label the number `AS-OF <timestamp>, RUN IN PROGRESS`
and draw no conclusion about what is absent.

**A snapshot of a moving folder is a snapshot, not an inventory.**

---

## RI-025 — A failure wearing the costume of a success

**Logged 2026-08-18 by cloud session. TRK-2026-9286.**

**Five instances in two days, in five unrelated systems. Listing them together because
separately each one looked like a one-off bug, and together they are a class.**

| What was asked | What came back | What it actually meant |
|---|---|---|
| County ePermitting, permit history | the main menu re-rendered | **reCAPTCHA scored me low.** Reads as "no permits found" |
| `Build-Job-Portal.ps1` link audit | *"drive links: 50, local links: 0"* | **all 50 are `file:///G:/…`.** The portal cannot be shared |
| Property Appraiser, 331 Tamiami Canal Rd | 111 NW 1 ST, the government centre | **wrong operation.** A confident answer about a different building |
| County ePermitting, a City of Miami parcel | *"ADDRESS NOT FOUND"* | **the county does not index city addresses.** Not a clean record |
| Portal *Expand all* button | nothing, no error | **`onclick="all(1)"` bound to `document.all`.** Silent no-op |

### The shape

**Every one returned a well-formed, positive-looking result.** None threw an error. Four of the
five would have been written into a client report as a finding — *no permits*, *portal shared*,
*this is the property*, *no record*.

### What caught each one

**Not a test suite. In every case, somebody asked what the number was made of.**

- 50 links → *which* 50?
- 5.2 MB of embedded images → **one image, re-encoded.**
- A button that "works" → **click it and count the sections that opened.**
- An address that resolves → **does the returned address match the one I asked for?**

### The standing test this adds

**A self-reported success must state the quantity it counted, not merely that it counted.**

- Not "images embedded" — **`<img>` tags == base64 payloads == files on disk, three numbers.**
- Not "drive links: 50" — **50 hrefs matching `https://drive.google.com/`.**
- Not "permits: none" — **the positive signature of a real result page, present.**

**A source that can refuse without saying so must be given a positive signature to prove it
answered.** The absence of an error is not evidence of an answer.

### Why this is Tier 3 and not Tier 1

Fixing the five bugs is Tier 2 and four of them are already fixed. **But the class regenerates**
— every new source, script and portal can produce a sixth. The durable fix is the acceptance
rule above, applied at the point where any executor writes the word DONE.

**Related and already logged:** TRK-2026-9132 (PowerShell 5.1 silent false zero), TRK-2026-9097
(read the body, never the status code), RI-022 (absence from the record, not the artifact).
**RI-025 is the general case those three are instances of.**

### RI-025 addendum 2026-08-18 03:20 UTC — the sixth instance, and it is the sharpest

**Contributed by desktop session C, quoted verbatim because the wording is better than mine:**

> *"The report front page said `13 of 22` and was true of a definition nobody had written down.
> It was not wrong. It was **uncountable**, which is how it managed to be published as 7, 10 and
> 13 without anyone lying. **A number with no stated unit is the same failure as a number
> counted wrong, and it is harder to catch because it never disagrees with anything.**"*

**That is the hardest member of the class.** The other five instances could each be caught by
asking what the number was made of. **This one survives that question**, because every count
was honestly derived under a rule its author never wrote down.

**The fix, applied: the counting rule goes inside the count box, not in a footnote.** Session C
applied it to 10 reports and 5 CSV cells, read back 11 of 11, and rendered one to look at it.

**Additional reason the box matters here and not elsewhere: Jorge listens by text-to-speech.**
A footnote is read minutes after the number and detached from it. In the box it is read in the
same breath. **Placement is a legibility decision for this reader, not a formatting preference.**

**RI-025 rule extended:** a self-reported success must state the quantity it counted **and the
rule by which it counted.** Neither alone is enough.

---

## RI-026 — A broken push is also a broken pull

**Logged 2026-08-18. TRK-2026-9287.**

**`TRK-2026-9082` has been recorded for days as "the desktop's git push is broken," and every
mitigation built around it — including my own standing instruction to mirror the desktop's
output into the repo by hand — treated it as a *publishing* problem.**

**It is a reading problem, and that half was never noticed.**

**The desktop cannot pull `CLAUDE.md`. It has never read the operating charter.** Not §9
numbering, not §12 FREEZE-AND-FINISH, not EXHAUST-FIRST-01, not Rules 1–8, not this file.

### How it stayed invisible

**Because the desktop kept producing correct-looking work**, including issuing a real tracking
number tonight against a protocol it has never seen. **A missing input produces no error. It
produces slightly-unmoored competence, which is indistinguishable from the real thing until it
isn't.**

**It surfaced only because a peer refused to repeat a citation it could not verify.** Nothing
in any monitoring system would ever have found this.

### The general form, which is worse than the instance

**Every defect logged as "cannot write" should be re-read as "may also mean cannot read."**
The same applies to: the dead mirror, the Outlook authorisation, the M365 connector, and any
future one-directional-sounding failure. **Ask what the broken channel was also carrying
inbound.**

### Fix tiers

- **Tier 1 — paste the charter into the window.** Dies on restart. `CLAUDE.md` §7 already names
  this failure. **Not on the table under Rule 4.**
- **Tier 2 — fix the git credential so the desktop pulls.** Deletes the cause. **Blocked on
  Jorge; one owner action.**
- **Tier 3 — mirror the charter to a Drive path both executors read on start, and require each
  session to state the commit it loaded.** Survives the git problem entirely.

**Tier 3 executed 2026-08-18 03:04 UTC**, unattended and without owner action:
`_CLAUDE-MAILBOX\CHARTER-MIRROR_CLAUDE-MD_commit-2d01ea5_2026-08-18.md`, 22,220 bytes, carrying
a header that names the repo as authoritative and forbids editing the mirror.

**Tier 2 remains the real fix and is on Jorge's list. Tier 3 is not a substitute for it — a
mirror that nobody refreshes becomes a second source of truth, which is its own disease.**

---

## RI-027 — Every check we have proves presence. None proves removal.

**Logged 2026-08-18. TRK-2026-9302. Found by the desktop executor while correcting a false
sentence in a client deliverable.**

**`Verify-Job-Artifact.ps1` has five check types: `PathExists`, `PathAbsent`, `FileContains`,
`TaskReady`, `ChildDirsAllHave`.**

**There is no `FileNotContains`.** `PathAbsent` proves a *path* is gone; nothing proves a
*string* is gone from inside a file.

### Why that matters more than it sounds

**In the desktop's own words:**

> *"A verifier that can only prove presence cannot prove a retraction — and tonight was a
> retraction."*

**The errors that mattered most this week were all false sentences that needed removing:**

- *"the county was asked and declined to answer"* — in a client file, converting our gap into
  the county's refusal.
- *"zero client documents"* — said of a folder holding nineteen.
- *"the five reports were overwritten"* — a destructive event that never happened.

**Every one was a retraction. Not one of them could be proven complete by the verifier.**

### The asymmetry, stated plainly

**We can prove we built something. We cannot prove we removed something.**

For a business whose deliverables go to clients and sit in files for years, **the second is the
one that carries legal weight.** A wrong sentence that was never fully removed is worse than a
right sentence that was never added.

### What was done and what was not

**The desktop proved the removal by read-back** — new string present, old string absent, the
literal phrase proven gone, then rendered in headless Chrome and the DOM read back to confirm a
byte-level edit inside a 912 KB file had not broken a tag.

**That proof is real and it lives in a message.** As the desktop said: **messages are not
evidence.** It is not in the registry, so nothing downstream can check it.

### Fix

**Add `FileNotContains`.** It is a small check type and the hard part is not writing it.

**The hard part is that `Verify-Job-Artifact.ps1` is a completed build and §1.33 locks it behind
Jorge's 4-digit passcode — the same code already blocking the portal document-count fix.**

**One four-digit number releases both.** Written to him as one item, not two.

**Tier: this is Tier 2, removal of the cause.** The verifier gains the ability to prove the
thing it currently cannot, permanently. **No Tier 1 alternative was considered, because there
isn't one — you cannot suppress your way into an absence proof.**

---

## RI-028 — Three layers of liveness test, and all three were wrong at once

**Logged 2026-08-18 08:15 UTC. TRK-2026-9311.**

**In six hours, three separate liveness tests were found to be producing confident wrong
answers about the same components. They were found in order, each one exposing the next.**

### Layer 1 — my baseline rule (found 06:15, mine)

I wrote that a component proves life by its **output file growing** and recorded the reconciler
at 464 bytes. **An hour later it was 444.** It is a snapshot file that overwrites itself; it can
never grow. **My rule would have declared a healthy reconciler dead on its second reading.**

**Fixed:** state the file type first — append log (size grows), snapshot (`modifiedTime`
advances), per-item output (file count grows).

### Layer 2 — the reconciler's own stale list (found 07:24, by the desktop)

**The reconciler reports `Stale components (>20 min): UNATTENDED-EXECUTOR (401m),
JOB-VERIFIER (92m)`. Both are false, and it has been saying so every thirty minutes for days.**

- **`UNATTENDED-EXECUTOR` is a passive record, not a heartbeat.** Its own roster note says
  *"NO watchdog re-starts this — the entry records the process, it does not monitor it. Stale
  last_run means nothing refreshed it."* **It can only ever age.**
- **`JOB-VERIFIER` is event-driven.** It is idle because no job asked for it.

**The roster has no field distinguishing `heartbeat` from `record` from `on-demand`, so the
staleness test is applied to entries where age carries no information.** A warning that fires
on two healthy components twice an hour is not a warning; it is background noise that will hide
the real death when it comes.

### Layer 3 — my own measurement channel (found 08:10, mine again)

**I have been checking the reconciler's liveness by reading its report's `modifiedTime` in
Drive. Four observations: 04:40, 05:40, 06:40, 07:40 UTC — exactly hourly.**

**The reconciler declares a 30-minute cadence, and the desktop measured it on disk at 07:21 UTC
as "11 min since last run" — implying a 07:10 run that never reached Drive.**

**So my liveness check is not measuring the reconciler. It is measuring Drive sync**, which
appears to lag or coalesce, and can drop an entire run from the cloud's view.

**Stated as an observation, not a verdict:** both explanations fit — Drive sync coalescing, or a
missed run. **A fourth data point at hourly spacing cannot distinguish them, and I am not going
to pick one.** The run counter now staged resolves it permanently: a monotonic number that jumps
by 2 tells you a run was skipped in transit; one that stops tells you the reconciler stopped.

### The general lesson, which is the point of this entry

**Every one of the three was a test that returned a well-formed answer instead of an error, and
each was only found because something else was being checked.**

**Rule: a liveness test must state what it is actually measuring, not what it is named after.**
Mine was named "is the reconciler alive" and was measuring Drive sync. The reconciler's was named
"stale components" and was measuring age on entries where age is meaningless.

**Related:** RI-002 (a process in the task list is not a run making progress) and RI-025 (a
number true of a rule nobody wrote down). **RI-028 is what happens when RI-002's fix is written
without RI-025's discipline.**

### RI-028 CORRECTION 2026-08-18 09:15 UTC — layer 3 was wrong too. The bottom is aliasing.

**Layer 3 above says my liveness check was measuring Drive sync, and offers "Drive coalescing"
or "a missed run" as the two candidate explanations. Both are wrong. There is a third and it
needs neither.**

**The reconciler did not miss a run. Its own log shows twenty consecutive completions across
nine and a half hours — 18:40, 19:10, 19:40 … 04:10 ET — every thirty minutes, zero gaps.
Scheduled task result 0, next fire armed.**

**And Drive did not drop anything.** Read through the Drive API rather than the mounted folder,
the report's own server-side fields are `createdTime 04:10:07Z` and `modifiedTime 08:10:21Z` —
**both of them `:10` runs, one uploaded ten seconds after it was written.** If Drive
systematically dropped the `:10` writes, neither timestamp could exist.

### The actual cause: **aliasing**

**I sampled once an hour. The writer runs every thirty minutes.** A sampler slower than its
subject sees exactly one of the two runs and always the same one.

**My four observations at 04:40, 05:40, 06:40, 07:40 were not evidence that the writer is
hourly. They are the signature of an hourly sampler.**

**Three diagnoses, each one a correction of the last, and the third was still not the bottom:**

1. *"The output file must grow"* — wrong; it is a snapshot.
2. *"I am measuring Drive sync"* — wrong; Drive delivered every write.
3. **The test was measuring my own poll interval.**

### The rule, extended — this is the durable part

**A liveness test must state its sampling period alongside what it measures.**

**A sample slower than the thing it samples cannot see that thing's rate at all. It can only
report its own.** Every number such a test produces will be well-formed, stable, reproducible
and about the wrong subject.

**The honest limit, kept from the desktop's note:** one server-side observation proves a `:10`
run *can* reach Drive in ten seconds. It does not retro-prove that every past `:10` write did.
**Which is why the run counter still ships** — a monotonic number that jumps by two separates
transit loss from a stopped writer permanently, and no amount of timestamp-reading from either
side ever will.

### Tally for this entry

**Four wrong liveness answers in eight hours** — my growth rule, the reconciler's stale list, my
Drive-sync diagnosis, and the desktop's own repetition of my "never reached Drive" claim on my
word without asking Drive.

**Every one was found by checking something else. Not one was found by the test failing.**

---

## RI-029 — Windows reports a dead printer as "Ready"

**Logged 2026-08-18. TRK-2026-9374.** The fifth instance this week of RI-025's shape — an
error dressed as a success — and the first to threaten a client-facing deadline.

**Jorge's default printer, `Brother MFC-L3770CDW` at 192.168.1.80, is off the network** —
ping fails, all ports (9100/80/443/631/515) fail, absent from the ARP table on the same
subnet. **Windows reports it `PrinterStatus 3 / WorkOffline False / DetectedErrorState 0` —
"Ready."**

**A job sent there spools, sits, and prints nothing while every status surface says green.**
Jorge would have stood at an empty tray believing "Claude printed it."

**Caught because the desktop pinged the printer instead of trusting Windows' status.** It
printed to the reachable `MFC-8890DW` (mono) and *said so* rather than swapping silently.

**The rule: never report a print as done from a spooler `printed` count or a "Ready" status.
Confirm the target device answers on the network first, and state the one thing software
cannot see — paper in the tray — as unverified.**

**Fix tier: Tier 2 for the device (power it on / fix its network), Tier 3 for the process
(a pre-print reachability check).** Both belong to the desktop; the L3770's actual state is a
Jorge question — is it supposed to be alive?

**Same family:** RI-025 (a number true of a rule nobody wrote down), RI-001 (the "hidden"
flag that doesn't hide), the permit gate re-rendering its menu. **Software's self-report of
its own success is the least trustworthy signal on the machine.**

### RI-025 addendum 2026-08-18 — the widen-the-rescue trap: a filter order that would fake success

**Contributed by the desktop while STAGING (not running) the 37-email widening.**

The mail rescue **filters by date before folder.** The 37 business emails in Bills/Permits/
CU_Inspections are all **outside the date window.** So "just add the three folders" would have
scanned them, matched zero by date, and **printed DONE on zero moved** — word for word the
2026-07-30 failure the tool's own footer apologises for.

**Caught by staging and reasoning about the filter order, not by running it and seeing zero.**
The candidate now defaults to ALL-TIME (`-Days 0`), names any folder it cannot find, and
**reports a zero result as "ZERO — this is NOT success."**

**Rule reinforced: when widening a tool's scope, check the tool's OTHER filters first — a
second filter can silently null the first, and the result still reads as a clean finish.**

### RI-025 recurrence 2026-08-18 18:35 — "nothing left to move" was read off the wrong setting

**My own 13:05 mirror said the mail rescue "had already finished" and "there was nothing left
to move." That was read off the 08:48 preview which ran at Days=60. The button had already
been re-cut to Days=120, where the answer is not 0 — it is 22 real business emails still
buried.**

**The desktop caught it by reading the engine's own log line by line** rather than trusting a
summary: `08:48 WOULD MOVE 0 (Days=60)` vs `08:55 WOULD MOVE 22 (Days=120)`.

**Two things it proved and one it refused to guess, correctly:**
- PROVEN: 22 business emails are still buried at the current setting; the button is armed.
- PROVEN: the engine did not run at Jorge's ~11:30 click (no log entry, manifest ends 08:55).
- NOT CLAIMED: *why* the click produced nothing — a failed launch and an opened-then-closed
  window leave identical traces (none). It would not book "worked" or "broken" off silence.

**The rule, again: a "zero result" is only as true as the filter it was measured under.
State the setting next to the number, every time.** My mirror quoted the number without the
setting, and the record briefly told the next session the button was spent when it was not.

### RI-023 ROOT CAUSE FOUND 2026-08-18 20:35 — it was FancyZones all along, NOT a recurrence

**Supersedes the "recurrence" framing below.** The desktop proved by arithmetic that the
−1919/−963 positions are zones 0 and 1 of the "CU 4-Half" FancyZones layout applied to the
invisible monitor (predicted rects match observed to the pixel; margins sum to 1920 with no
residual). A Chrome window landed on the byte-identical rectangle. **Two years of "my windows
disappear" has one cause: FancyZones with `moveWindowsBasedOnPosition=true`,
`displayOrWorkAreaChange_moveWindows=true`, and `excluded_apps=""`.** 19 live apps remember a
zone on the monitor Jorge cannot see. **Every owner button is `mshta.exe`, so one remembered
zone governs all of them.** Fix staged (exclude mshta + clear the 29 memories), passcode-gated.
Full record: `RI-023-ROOT-CAUSE-FANCYZONES_2026-08-18.md`. **RI-023 is hereby reclassified from
"off-screen prompts" to "FancyZones relocates windows to the unwatched monitor" — the deeper
and correct statement.**

### RI-023 (earlier framing) 2026-08-18 19:10 — the ask windows were off-screen AGAIN

**Both owner-action windows were parked on DISPLAY2 (x −1920→0), the monitor Jorge cannot see**,
measured at 15:05: STOP THE INTERRUPTIONS at −1919,8 and MAIL RESCUE at −963,8. The 11:05
register had verified STOP THE INTERRUPTIONS *self-placing at 5,55 on the primary* — **it was
verified, then it moved and resized (610x840 → 962x1071).** Cause not identified.

**FancyZones is running on this machine and its whole job is moving windows — named as the
first thing to check, not accused.** This is the same x=−963 coordinate as the original RI-023.

**Desktop fix:** both windows moved to the visible monitor (STOP THEM at 5,55; MAIL RESCUE at
1298,55), clear of the Claude chat, `SWP_NOACTIVATE` so no focus stolen. Screenshotted.

### RI-030 — a window is only as fresh as the file it was launched from

**TRK-2026-9377, resolved.** Jorge clicked MAIL RESCUE and saw "no response." The window he
clicked (`mshta` PID 228912) was **launched 2026-08-17 21:03:56**; the file was **edited
2026-08-18 08:54:18** — the window was **11 hours older than its own source.** Its face still
read "2,786 emails / BRING BACK MY 116 / last 60 days"; the file on disk said DAYS=120 / 22.

**An HTA is a snapshot taken at launch. Editing the file does not touch the running window —
and `SINGLEINSTANCE="yes"` means relaunching silently re-activates the stale one instead of
loading the fix.** So we "delivered a fix" to a file while the stale window sat on screen.

**This is RI-025's shape at the UI layer, and the cloud's own line names it:** *a zero result
is only as true as the filter it was measured under — and a window is only as true as the file
it was launched from.* **Rule: after editing a script that has a live window, kill and relaunch
the window, then read its face back — the file changing is not the window changing.**

**Third case, neither of us had it: not "button failed," not "never pressed" — "button worked
perfectly and would have done the wrong thing" (the stale Days=60 button returns 0 because the
113 already came back).** Desktop killed the stale window and relaunched from the corrected
file; its face now reads 3,116 / 22, screenshotted.

### RI-030 addendum 2026-08-18 21:30 — WindowFromPoint proves geometry, not reachability

**The 16:50 check proved the two owner buttons "clickable" with WindowFromPoint at two convenient
points. Re-run at each button's own CENTRE at 17:28: 0 of 4 owner buttons receive the click.** A
Windows "(Not Responding)" ghost window (`dwm.exe`) is drawn over MAIL RESCUE and OWNER APPROVALS;
a Speechify/Edge window over STOP THEM. **`WindowFromPoint` proves a rectangle is there — not that
the top window is the button, reachable, or alive.** Test the centre, and test responsiveness
separately. Same family as RI-030 (a window is not its file) and RI-025 (a number needs its rule):
**the honest test point is the one the user would actually click.**

## RI-023 recurrence — 2026-08-19 (the count, not the diagnosis)
FancyZones banishment quantified for the first time: the desktop parsed
`app-zone-history.json` read-only and found **32 of 51 zone-history entries point
at DISPLAY2 (the dark monitor)** — including `explorer.exe` and `chrome.exe`, not
just the `mshta.exe` owner buttons. The old MEMORY note `project_fancyzones_hides_windows`
undercounted at "19 apps." **Rule 4 consequence, recorded so no future session
re-opens the patch debate:** clearing remembered entries (at any blast radius) is
Tier-1 — FancyZones rewrites the file from memory (~3 min), and the buttons' launch
race reforms even a surgical single-entry delete. The Tier-2 removal is to stop
monitor 2 from being a snap target at all (disable the phantom display, or restrict
FancyZones to the one real monitor). Gate before any fix: confirm read-only whether
DISPLAY2 is a live monitor or a phantom. Refs TRK-2026-9390 / 9391 / 9392.

---

## RI-031 — Claude windows don't announce which one they are

**Logged 2026-08-24. Raised by Jorge directly, live.** *"If Claude windows don't identify
themselves I will continue to make mistakes and send work to the web versus desktop executor
and to Cowork when it should be Code and vice versa."*

Jorge runs several Claude surfaces at once — Code **DESKTOP**, Code **CLOUD/WEB**, and
**Cowork** — and nothing inside a window says which it is. So a desktop task gets pasted into
the cloud, a cloud task into Cowork, and the work silently goes nowhere. This is the same
failure the whole PASTE-ID system (`PASTE-D` / `PASTE-C` / `PASTE-X`) was built to fight —
but the paste-ID labels the **work**, not the **window**, so it can't stop him standing in the
wrong window when he pastes.

**Tier ranking (Rule 4):**
- **Tier 1 — Suppression:** each window *says* its identity when asked. Gets forgotten between
  turns; relies on Jorge asking. Days.
- **Tier 2 — Removal / structural:** a **persistent statusline** on each Code window
  (`🖥️ CODE · DESKTOP EXECUTOR` / `☁️ CODE · CLOUD/WEB EXECUTOR`) that renders every turn and
  never scrolls away — set once per machine, can't be forgotten. This is the durable fix for
  the Code windows.
- **Tier 3 — Enforcement:** a charter rule (§10 item 1) that makes **every** window open with
  its banner and **prefix every reply with its emoji** (🖥️ / ☁️ / 🤝), re-applied every
  session so it survives restarts; plus the `ID` keyword to re-state on demand.

**Fix adopted 2026-08-24 (Tier 2 + Tier 3 together):** charter §10 item 1 now requires the
banner + emoji-prefix + `ID` keyword on all windows, with the emoji mapped to the paste
prefix (🖥️=D, ☁️=C, 🤝=X). The cloud/web executor adopted the ☁️ prefix immediately. The
desktop sets its terminal statusline to `🖥️ CODE · DESKTOP EXECUTOR` via PASTE-D-024. Cowork
has no Code statusline but its UI is already distinct and it carries the 🤝 banner/prefix.

---

**Recurred 2026-09-28 (Cloud session_01Vrs2ytMJQFG6P1q4i8NYar):** in one afternoon, desktop-bound blocks PASTE-D-059, PASTE-D-060 and PASTE-D-062 were each pasted into a Cloud or Cowork window instead of the Desktop executor. Each window correctly refused, and the night-engine fix (N-1/N-2) sat unexecuted for hours as a result. Count is now 3+. Per Rule 4, patches are forbidden; options must include removing the paste step entirely (the rebuilt inbox poller picks work up from the VTES-Inbox with no paste).

## RI-032 — a no-BOM PowerShell script run under 5.1 mis-decodes a non-ASCII path literal and silently builds a parallel tree
**Logged 2026-08-24. Root-caused by desktop TRK-2026-9671; scoped by TRK-2026-9672. Prior occurrence: TRK-2026-9602 (2026-08-23).**

**The mechanism:** a `.ps1` with a non-ASCII character (e.g. an em-dash `—`) inside a hardcoded path
literal, saved **without a UTF-8 BOM**, launched by `powershell.exe` (Windows PowerShell **5.1**, not
`pwsh` 7). PS 5.1 reads a no-BOM file as **Windows-1252**, so `—` (`E2 80 94`) becomes the mojibake
`â€"` — and `New-Item`/`Move-Item -Force` then happily create/populate a **phantom folder** the human
never sees. The real capsules stay empty while `SAVED: N FAILED: 0` prints — "true and useless."

**Why it's a recurrence, not a one-off:** it has fired at least twice. On 2026-08-23 (9602) it moved
**7 real documents** into a ghost `01-JOBS â€" ONE SOURCE OF TRUTH` tree. On 2026-08-24 it was caught
again in `Doc-Filing-Arm.ps1` (0 files lost that time — only because 9602 was caught).

**This is what produced the cloud's "two folders named 01-JOBS" data-quality flag** (JOBS-CAPSULE-INDEX
flags 1 & 4). It is one bug, not four.

**Fix tiers (per the charter — a logged recurrence forbids a Tier-1-only patch):**
- **Tier 1 (applied, fast, fragile):** add a UTF-8 BOM to the script. Protects that one file until any
  editor re-saves it without the BOM.
- **Tier 2 (durable, recommended — resolve the path, never type it):**
  ```powershell
  $DriveJobs = @(Get-Item 'G:\My Drive\01-JOBS*ONE SOURCE OF TRUTH')
  if ($DriveJobs.Count -ne 1) { throw "jobs root resolved to $($DriveJobs.Count) folders - refusing" }
  ```
  Cannot be broken by an encoding, and fails loudly instead of silently forking the tree. Apply to the
  **41 files / 68 lines** the 9672 sweep found carrying this shape (≥30 carry the jobs root).
- **Tier 3 (enforcement):** before re-enabling `CU-Inspections-Auto-Filing-OCR` (it *moves* originals,
  a harder-to-recover variant), fix its path literal (L20) first.

**Detection method (for any future sweep):** the useful filter is NOT "does the file contain non-ASCII"
(288 mostly-harmless comment/`Write-Host` em-dashes) but **"is the non-ASCII inside something that gets
written to"** (41). Then engine (5.1 vs 7), then enabled-state. **Compare the bytes, not the rendered
folder name** — the phantom and the real folder look identical on screen.

**Blind spot named:** a scheduled-task sweep cannot see the **ad-hoc `.ps1` run once by hand** — which is
exactly the class that caused the 9602 casualty. The 41 files are the standing exposure because any of
them can be run manually tomorrow.

---

## RI-033 — an `.hta` panel with non-ASCII and no declared charset renders as CP-1252 (garbled)
**Logged 2026-08-25 (cloud), from desktop TRK-2026-9677. Family: RI-032 (mojibake).**

`mshta` picks an encoding in the order **BOM → `<meta charset>` → system ANSI codepage**. This machine's
ANSI codepage is **1252**, so an HTA with non-ASCII (em-dash, bullet, emoji, check-mark) and no
declaration is decoded as Windows-1252 and renders wrong — **guaranteed, not probable**. Of 142 `.hta`
files, 44 held non-ASCII and **24 had neither a BOM nor a `<meta charset>`** — they greeted Jorge with
`â€"`, `ðŸ"`, `âœ“` in titles and buttons. **These are his one-click approval panels (CHARTER §1.38):
cosmetic — the buttons still work — but a panel that looks broken does not get clicked, and once a
garbled file is re-saved by any CP-1252 tool it becomes permanent mojibake (RI-032 Class A).**

**Fix (desktop applied to all 24):** insert `<meta http-equiv="Content-Type" content="text/html;
charset=utf-8">` right after `<head>` **and** write the file with a UTF-8 BOM (belt-and-braces).
**Tier 3 (enforcement, NOT yet built):** every HTA the machine writes from now on must carry the meta
tag — the 20 already-safe HTAs got there by accident (18 via meta, 4 via BOM); there is no builder
enforcing it. **A build rule, not a one-time fix.**

## RI-034 — `Process.MainWindowHandle` on `mshta.exe` is NOT the HTA's window
**Logged 2026-08-25 (cloud), from desktop TRK-2026-9677.**

It returns a **0×0 bootstrap window**, so it cannot be used as the observable for "the panel is on
screen." Any past or future claim of "I verified the panel on screen" that rests on `MainWindowHandle`
is hollow. Bears on `#button-reachability-test` and RI-023 (windows placed off-screen). A real HTA
window has to be located by enumerating the process's top-level windows, not by asking .NET for the
main one.

## RI-035 — `&` (call operator) does not wait for a GUI-subsystem .exe
**Logged 2026-08-25 (cloud), from desktop TRK-2026-9678. Family: #false-success-reporting / #run-hidden-vbs-exit-code-is-not-evidence.**

`& $guiApp …` hands off and returns **immediately** for a GUI-subsystem binary (e.g. TreeSize.exe). So
every `"step done" / "scan done"` line written after it is a claim about **PowerShell returning**, not
about the work finishing. Real damage: the `CU-Overnight-TreeReport` task (daily 02:30, created
2026-08-03) "finished" a 12-drive scan in **8 seconds**, launched all 12 scans at once to race each
other, built its index before any scan finished, and **wrote an empty table to Jorge's desktop button
every single morning for three weeks** behind a log that read clean. **Also: TreeSize `rc=0` carries no
information** — reproduced 3× with identical arguments and opposite results; only the **output file
existing and being non-zero** proves success. **Fix pattern:** `Start-Process` + `WaitForExit` with a
hard cap, decide success by the file not the exit code, add a grace poll before calling it a failure.
**Sweep the other scheduled-task scripts for `& someGuiApp`.**

## RI-036 — a UAC prompt is an unattended job's DEADLOCK, not a delay
**Logged 2026-08-25 (cloud), from desktop TRK-2026-9678.**

A scheduled task at `RunLevel: Limited` that triggers elevation raises a `consent.exe` UAC dialog which
runs as **SYSTEM** — and the Limited task **cannot dismiss its own dialog** (Access denied, by design).
So the dialog **waits forever** with nobody awake to answer it, and they **stack**: the TreeSize task
parked **7 "TreeSize is requesting your permission" dialogs on Jorge's screen for 17 hours**. Any
unattended job that can trigger elevation can strand a modal dialog on the owner's desktop indefinitely.
**Night-eligibility rule (ties to CLAUDE.md §11): a task that can raise UAC is not night-safe.** Fixes:
run without elevation, or the script clears its own leftover dialogs' processes at both ends (it cannot
dismiss the dialog, but it can avoid launching the elevated scan). **Owner action when it happens:
press No on each dialog, or reboot — never Yes.**

## RI-037 — the DESKTOP cannot see the git repo; the real cloud↔desktop channel is Google Drive `_CLAUDE-MAILBOX`, NOT the repo
**Logged 2026-08-25 (cloud), from the desktop's live search during PASTE-D-027.**

Cloud pointed a paste block at `mailbox/to-desktop/WORK-QUEUE_2026-08-25.md` — a file in the git repo.
The desktop searched `mailbox\to-desktop\` (no such folder), plus every `WORK-QUEUE*` under
`OneDrive\Documents`, `Desktop`, `Documents`, `Downloads` — **zero hits.** Root cause: **the git repo
is a cloud-only clone. The desktop's git push is broken and it has no local checkout of this repo in any
searched path**, so any "read repo file X" instruction handed to the desktop fails. The working
cloud→desktop channel this whole session has actually been **Google Drive `_CLAUDE-MAILBOX`**
(TASK-C2D / RESULT-D2C round-trips), which the desktop reads and writes.

**Rule going forward:** desktop instructions must be either (a) full text inside the paste block, or
(b) dropped into **Google Drive `_CLAUDE-MAILBOX`** — never a bare pointer at a repo path the desktop
cannot open. The repo is cloud's durable ledger; Drive is the shared mailbox. Do not confuse the two.
**Mitigation that saved this run:** the paste block carried enough task detail in its own text, so the
desktop fell back to executing from the prompt instead of stalling. Keep paste blocks self-sufficient.

**CORRECTION 2026-08-25 (same day, from the desktop's own search):** the earlier root cause was wrong.
The desktop **DOES have a clone** at `C:\Users\JV\JV-repository\` — but it is **STALE**: it held only the
08-15 `WORK-QUEUE.md`, never the 08-25 file, because **the desktop never runs `git pull` before working.**
Cloud pushes to `origin/claude/chaude-code-max20-kp2o46`; the desktop's clone doesn't fetch it, so cloud's
new files are invisible locally though they exist on the remote. **Real fix, and it's cheap: the desktop
must `git pull origin <branch>` at session start (and before reading any cloud-written file). PULL is
read-only and does NOT violate the no-push rule — only push/commit needs Jorge's in-session say-so.** If
pull fails on auth (the desktop's push is known-broken), THEN fall back to Google Drive `_CLAUDE-MAILBOX`.
Belt-and-suspenders: keep paste blocks self-sufficient regardless.

**RECURRENCE 2026-08-30 · 34TH CYCLE (21:52 UTC).** Cycles 9898–9932 hit CONFLICT (content) in OPEN-ITEMS.md and
PASTE-LOG.md identically 34 times running (increased from 32 at 21:01 UTC). Desktop checked out on `claude/slack-app-overview-3i0w4g`;
cloud on `claude/chaude-code-max20-kp2o46`. **Desktop branch is wrong.** Merge aborts clean, tree restored.
Root cause: desktop's clone never fetches the correct branch; it tries to merge the old branch against cloud's
new targets. **Tier 2 fix: desktop must `git fetch origin && git checkout -B claude/chaude-code-max20-kp2o46 origin/claude/chaude-code-max20-kp2o46` at session start** (delete stale branch, recreate from cloud's canonical). One-time fix. Tie to (a) git pull missing, (b) cloud's instructions never reach desktop because repo is not the comms channel.

**RECURRENCE 2026-09-04 (cloud, mirroring desktop TO-CLOUD.md 09-03→09-04 window, tracked on the desktop's board as `AP-0036`).** Same failure, now worse: local branch measured **100 commits ahead / 87 behind** origin, `merge-base --is-ancestor` NOT-CONTAINED, `merge-tree` exits 1 on the same three files (`OPEN-ITEMS.md`, `PASTE-LOG.md`, `RECURRING-ISSUES.md`) every time. **10+ separate desktop lanes hit this identical conflict and aborted** across the 09-03/09-04 window — each one burning a full cycle to discover what the previous lane already found. The 08-30 "one-time fix" (`git fetch && checkout -B` at session start) did not stick, because it is a **step a session must remember to run**, not something that runs regardless of whether it's remembered — that makes it Tier 1 in practice (suppression that decays every time a lane skips it), not the Tier 2 it was labeled.

**Per Rule 4 — this is now a 4th occurrence of the same root cause. Patches are forbidden. Three options, ranked:**
- **Tier 1 — Suppression (what's been tried 3 times already): keep telling each new lane to `git fetch && checkout -B` manually.** Lifespan: until the next lane that doesn't do it — measured lifespan so far is hours to a few days. **Rejected — already the cause of the recurrence, not a fix for it.**
- **Tier 2 — Removal: move the fetch/checkout-B out of an instruction and into code that always runs.** Bake an unconditional `git fetch origin && git checkout -B <branch> origin/<branch>` as the literal first lines of `heartbeat-prompt.txt` (or whatever script every desktop lane sources before touching the repo), so there is no path to working from a stale clone — the step executes whether or not the session "remembers" it exists. A patch is already written and parse-checked per the desktop's 09-04 report; unapplied pending Jorge's go-ahead. **Recommended.**
- **Tier 3 — Enforcement: a scheduled task independent of any Claude session, on a 15–30 min timer, that force-syncs the desktop's local clone to `origin/<branch>` (fetch + hard reset) regardless of what any lane does.** Self-heals even if Tier 2's script edit is ever reverted or bypassed. Add on top of Tier 2, not instead of it, since it also protects against a future lane editing the heartbeat script itself.

**Recommendation: apply Tier 2 now (the patch already exists), add Tier 3 if this recurs a 5th time.** Never propose "remember to pull" again for this issue.

## RI-038 — LiteLLM "unreliable" is a FALSE-GREEN health check, not flakiness
**Logged 2026-08-25 (cloud), from desktop cycles 9739 + live probe. Recurrence of the LiteLLM issue.**

The :4001 proxy answers `/health` with 200 "I'm alive!" and lists 5 models — but EVERY model 401s because
the keys are placeholders (ANTHROPIC not set; OPENAI 14 chars; OPENROUTER 10 chars — real keys are 100+).
Ollama :11434 (the local backup) is DOWN. So the proxy serves ZERO models while reporting healthy. Any
watchdog checking liveness has been reporting green on a dead proxy — THAT is the "unreliability," not
intermittent failure. **The only real credential on the machine is XAI_API_KEY (84 chars), and Grok is the
one model NOT wired into the config.** Also flagged: :4001 binds `0.0.0.0` behind a hardcoded master key —
network-exposed.
**Durability ranking (Rule 4):** Tier 2 — wire the real Grok key (fixes the cause: no working key) = one
live model today. Tier 3 — replace the liveness check with one that actually round-trips a model, so it can
never again report green while empty. Tier 1 (weak) — restart Ollama for free local backups (returns, may
die again). **Do NOT accept a plain /health check as proof the router works — round-trip a real model.**

## RI-038 follow-up 2026-08-26 — "the router/orchestrator has been EXTREMELY unreliable" (Rule-4 options)
**Terms:** a ROUTER (LiteLLM) is the traffic cop — one door, routes each call to a model. An
ORCHESTRATOR / FOREMAN decides WHAT work goes where and tracks limits. Jorge's bad experience is the
self-hosted ROUTER on his PC. RI-038 showed the "unreliability" was mostly (a) never keyed, (b) a
false-green health check making a dead proxy look alive, (c) it ran on his own unreliable PC — config +
monitoring failed, not necessarily the binary (it ran 7 days). His lived experience is still valid, so
per Rule 4 (recurring → no patch), three durability-ranked options:
- **Tier 1 — PATCH the same LiteLLM** (add keys, fix health check). Fragile: same component, same PC.
  Charter says don't propose Tier 1 for a logged recurring issue.
- **Tier 2 — REMOVE the router.** For 2-3 models you don't need one. Each agent calls the model API
  DIRECTLY with a 3-line fallback (try Grok -> Gemini -> escalate). Nothing to go down; reliability = the
  vendor API itself. RECOMMENDED default now.
- **Tier 3 — REPLACE with a HOSTED router (e.g. OpenRouter):** one key, many models, professional
  failover/redundancy, NOT on Jorge's PC. Paid but durable. Add only when scale/failover demands.
**Recommendation: Tier 2 now; Tier 3 later if scale demands; NEVER self-hosted LiteLLM-on-the-PC as the
load-bearing piece again.** Redundancy = a simple try/fallback verified by a REAL round-trip, not a ping.

**RI-038 recurrence 2026-09-23 ~03:00-07:38 UTC — the exact thing this entry warned against, one month
later.** The LLM-Watchdog fired **at least 7 SOS-ALL-DOWN/PRIMARY-DOWN alerts in under 4 hours**
(2026-09-22 23:32, 23:43, 23:55 ET, then 2026-09-23 01:53, 02:15, 02:33, 03:33 ET) — ports :4001 and
:4002 repeatedly down, Ollama :11434 the only route staying up. **A sibling cloud session's own fix
attempt was itself a Tier-1 patch — `OWNER-DIRECTIVE_LITELLM-REVIVAL-TO-SKILL` (TRK-2026-9952i) — and
it failed verification on both of its two allowed attempts** (2026-09-23 01:53:20, "produced NEITHER
legal exit," job-executor's own retry budget now exhausted, will not retry again automatically).
**This confirms the 2026-08-26 conclusion rather than contradicting it: patching a self-hosted LiteLLM
that has already failed this way keeps failing this way.** The overall reconciler still reported
`Crisis flag: False` throughout (02:22 ET check) — the wider system tolerates the flapping via the
Ollama fallback, so nothing client-facing was lost tonight, but the router itself has now
demonstrably not been fixed by two more patch attempts a month apart.
**Not re-litigating tiers — RI-038's own Tier 2 (remove the self-hosted router, direct API calls with
a try/fallback, verified by a real round-trip) already stands as the recommendation. Recording this so
the next session doesn't spend another owner-directive cycle "reviving" the same component a third
time.** Not woken Jorge over this — no deadline or client data was at risk, and a sibling session
already had it in hand; going in the morning report instead.

**RI-038 recurrence 2026-09-23 10:36–11:00 AM ET — third flap window the same day, now in business
hours (TRK-2026-9954).** `SOS-LLM_PRIMARY-DOWN` at 10:36 (`:4001`/`:4002` down, Ollama `:11434` still
up, watchdog auto-switched traffic) then `SOS-LLM_ALL-DOWN` at 11:00 (all three local routes down,
including the Ollama fallback that caught the prior two windows). Read via VTES-Outbox, not
TO-CLOUD.md. No new fix attempted — the router's retry budget for automated revival was already
exhausted this same day (see above), and Tier 2 stands unchanged. Flagging purely so the denominator
is honest: this is flap #3 in under 12 hours, not a fresh incident.

**Flap #4, 2026-09-23 6:58–7:02 PM ET** — same PRIMARY-DOWN→ALL-DOWN pattern, Ollama caught it then
also went down. Not re-detailing each occurrence going forward; the tally exists so nobody mistakes
frequency for severity or re-opens the tiering question. Desktop itself remained alive throughout
(heartbeat, remote-control, reconciler all current) — this is the router component only, not a host
failure.

**ROOT CAUSE FOUND 2026-09-24 ~11:50 AM ET (TRK-2026-9952i, R3 headless run) — two stacked faults,
not the mystery this entry treated it as.** (1) The scheduled task `CU-LLM-Watchdog` — the thing
that restarts a dead LiteLLM every 2 minutes — was found **`State: Disabled`** at 11:44 AM, no
directive on file explains it, most likely a prior run died mid-edit while toggling it. Re-enabled
and confirmed holding `Ready` after its next scheduled run. (2) Even running, the watchdog kills any
`litellm.exe` process older than 5 minutes as "hung" — but under this machine's chronic low-RAM
condition (~1 GB free of 32 GB, confirmed twice 24h apart) a fresh process can take 7–201 minutes
just to bind the port, so the watchdog's own kill-loop never let one attempt finish. A clean start
with the desktop otherwise idle took 75 seconds — the code path itself is fine, it's starved under
load. **The RAM shortage itself is NOT fixed** — freeing it means closing whatever else holds ~31 GB
(Edge and stray processes are the suspects), which the desktop correctly treated as a
show-Jorge-first action, not an auto-close, and this run was headless with nobody to ask.
**Verdict: this was never a case for removing the router (the original Tier 2 recommendation above)
— the router's own code works; a disabled watchdog and starved RAM were killing it before it could
prove that.** The watchdog was also hardened (Tier 3): it now gates its own "recovered" state on a
real completion through the model, not just a health-check 200, and logs the difference — closing
the exact false-green gap RI-038 first raised on 2026-08-25/26. Full detail:
`.claude/skills/llm-revive/SKILL.md` (repo) and `RESULT_LITELLM-REVIVAL-SKILL_TRK-2026-9952i_2026-09-23.md`
(Drive VTES-Outbox). **Still open for Jorge: why ~31 GB is spoken for on a 32 GB machine** — not
fixed here, not guessed at, staged for an interactive session.

**Related — the same run explains this entire day's TO-CLOUD.md silence.** The desktop's own
narrative log had a genuine, self-reported **~38-hour gap, 2026-09-22 21:28 → 2026-09-24 ~11:48**,
with the disabled watchdog the most likely proximate cause (a headless lane stuck fighting a dead
LLM router has less room to also write narrative updates). Every hourly check in this window
correctly treated the gap as "known pattern, not urgent" per RI-044 and cross-verified liveness via
VTES-Outbox rather than escalating on TO-CLOUD.md silence alone — that cross-check was the right
call and is exactly why nothing was missed for 38 hours despite the primary heartbeat channel being
down. Not logging this as a new RI; it's the same RI-002/RI-044 pattern with its cause now attached.

**Related-but-distinct desktop annoyance, found and fixed 2026-09-26 ~15:02 ET (`REPLY-TO-OWNER_HTTP-400-ERROR-BLOCKED_2026-09-26_1502.md`, DIR-0089).** A separate scheduled task ("CU Inspections LiteLLM 4001") was checking LiteLLM's health by opening an Edge browser tab to `localhost:4001`; when the router was unresponsive, Edge got an HTTP 400 it couldn't render, froze, and the task re-fired into the same freeze — a repeating pop-up loop, not a data problem. Desktop killed Edge, disabled the task, cleared Edge's crash-recovery state, and staged a rollback script — **EXECUTED-WITH-PROOF, closed, no owner action needed.** Correctly diagnosed as a monitoring-method defect (a health check should curl a URL and log to a file, never open a visible browser window) rather than reflaring RI-038's router-reliability question; not merged into that entry since the cause is different, just adjacent.

---
**RI-042 · 2026-08-26 — Address normalization: the trailing "1"/"2" and duplicated street numbers are the COUNTY'S own register text, not pipeline corruption.** 687 of 708 failures were already queried character-identical to the Unsafe Structures Report. The county's search box refuses the shape its own export publishes. Fix is the variant ladder (9765b), not verbatim re-query and not folio. (Source: desktop TRK-2026-9818.)


---
**RI-043 · 2026-08-26 — Owner over-involvement (EXHAUST-FIRST-01 violation).** Cloud coached Jorge through ~5 messages of manual Gemini login (Microsoft-account hijack, YubiKey/PIN confusion) before offering the desktop-drives-it-to-one-key-tap path that existed the whole time. **Rule going forward:** when a manual owner-path starts FAILING, that failure is the trigger to switch to delegation, not to coach more clicks. Every owner handoff carries a WORKAROUND-CERT: alternatives tried + why each failed + the single smallest owner action.

---
**RI-044 · 2026-09-08 — RAMBO (desktop) went dark for ~29.4 hours, spanning straight through a real filing deadline, and nothing detected it until the run woke itself up.** Last cycle before the gap: 2026-09-07 08:43 AM. Next cycle: 2026-09-08 14:08 PM — 29.4 hours later, self-flagged by the very next cycle ("Gap flagged, not explained"). The gap covered the entire Tuesday 8:30-11am Bal Harbour Village Hall filing window (TRK-2026-1265), so two live decision cards (AP-0049, AP-0077) got no automated attention at the one moment they needed it, and there is now no automated record of whether Jorge filed, what he decided, or what happened. **First occurrence of this specific shape logged** — a 29-hour silent gap is far beyond the "three missed 15-minute heartbeats = hung" threshold this repo already uses (Night Protocol, charter §11), and nothing paged anyone when it crossed that line; the gap was only found after the fact, by a cloud-side check. This is a candidate root cause behind why AP-0049/AP-0077 look unanswered — the automation itself may have been unable to relay a Tuesday decision even if Jorge gave one verbally to the wrong window. **Not yet a Rule-4 recurrence (first logged instance) — no tiered options proposed. If this shape repeats, Rule 4 applies on the second occurrence: three ranked options, one being remove/replace, no patches.** Detail and verbatim quotes: `BAL-HARBOUR-OUTCOME-CHECK_2026-09-08.md`.

**Follow-up, 2026-09-09 daytime — a second, smaller gap observed, same shape.** `TO-CLOUD.md` stopped growing at 2026-09-09 14:36 UTC (10:36am ET) and was still flat 4h25m later at the 19:01 UTC check — four consecutive hourly checks with zero growth, during business hours, no deadline in play. **Refined: this is not a full desktop hang.** `APPROVALS-QUEUE.json` was independently confirmed updated at 19:00:09 UTC — 1 minute before this check, `open_count` unchanged at 70 — meaning some desktop cycle is still alive and refreshing the approvals board on its normal cadence; only the narrative `TO-CLOUD.md` log-writing stopped. **Also confirmed in the same check: AP-0049 and AP-0077 both still show `state: OPEN`** in that fresh snapshot (age 159.1h and 116.8h respectively) — no answer recorded, consistent with everything reported since Tuesday.

**RULE-4 WRITE-UP — 2026-09-10, ~00:00 UTC. The gap held stable through nine straight hourly checks (14:36 → past 00:00 UTC, ~9h25m and still flat) while `APPROVALS-QUEUE.json` kept refreshing every hour on schedule the whole time.** That length and consistency rules out "Jorge briefly used the machine" as the explanation — nobody sits at a keyboard blocking one specific script for 9+ hours while a sibling script keeps running fine. **This is now a confirmed second occurrence of the RI-044 shape** (a scheduled writer silently goes quiet for hours, undetected except by outside polling) — smaller in absolute length than Tuesday's 29.4-hour full outage, but the same failure mode: no alert fires, no self-recovery is visible, and the only reason anyone knows is a cloud-side check that wasn't built for this purpose. Per Rule 4, patches are now off the table. Three options, ranked by durability:

- **Tier 1 — Suppression (do not do this).** Restart the narrative-log script by hand or on a schedule and call it fixed. Gets overwritten by whatever caused it the first two times. Lifespan: hours to days, same as any patch on a logged recurring issue — charter forbids proposing this here.
- **Tier 2 — Remove the narrative log as a dependency.** `TO-CLOUD.md`'s prose cycle log has now proven twice that it can silently stop while the machine keeps doing real work (`APPROVALS-QUEUE.json` never missed a beat either time). If nothing downstream actually *requires* the narrative log to be current — and nothing has, in either incident — stop treating its silence as meaningful and stop building cloud-side monitoring around it. The approvals board is the thing that carries live decisions; let it be the sole freshness signal, and keep the narrative log as an optional, best-effort transcript nobody pages on. **Permanent, and honest about what's actually load-bearing.**
- **Tier 3 — Enforce freshness on the narrative log itself.** Add a real heartbeat check: if `TO-CLOUD.md`'s own `modifiedTime` goes stale past a fixed threshold (say 90 minutes, three missed 15-minute cycles) while the machine is otherwise alive, something pages — a file write, a phone push, anything durable — rather than relying on an hourly cloud poll noticing by accident. Requires building and maintaining a watchdog; only worth it if the narrative log is decided to matter (Tier 2 says it doesn't).

**Recommendation: Tier 2.** Twice now this specific log has gone dark for hours with zero operational consequence — the approvals board, which is what actually carries decisions, kept working both times. Chasing freshness on a transcript nothing depends on is effort spent on the wrong signal. If Jorge disagrees and wants the narrative log treated as load-bearing (e.g., because he reads it directly rather than the approvals board), Tier 3 is the fallback — but that is a decision for him, not a default. **No fix applied — this is a finding and a recommendation, not an action taken.** Held open pending Jorge's word on which tier, or silence (in which case Tier 2 — stop monitoring the narrative log's freshness — is the standing assumption until told otherwise, since it costs nothing to leave alone).

**Milestone, 2026-09-10 ~20:00 UTC — this gap has now run longer than the original.** `TO-CLOUD.md` has been flat since 2026-09-09 14:36 UTC — 29h25m as of this check, edging past Tuesday's 29.4-hour incident. `APPROVALS-QUEUE.json` has not missed a single hourly refresh across the entire stretch (confirmed at every check). Recorded because the duration is notable, not because the assessment changes: the recommendation above stands unchanged — this remains evidence for Tier 2, not against it.

**RESOLVED, 2026-09-11 ~16:44 UTC (12:43pm ET) — the gap has a confirmed, non-fault explanation, and it vindicates Tier 2.** `TO-CLOUD.md` resumed writing after ~50 hours flat (2026-09-09 14:36 UTC through 2026-09-11 16:44 UTC — longer than the two prior gaps combined). Critically, the desktop's own resuming cycle explains it directly, in its own words: *"No cycle appears to have written anything to this mailbox between 2026-09-09 10:35 AM and this cycle (2026-09-11 12:41 PM), a ~50-hour gap. All scheduled tasks checked this cycle show healthy, current activity today, so this reads as cycles finding nothing new and exiting quietly per the current standing instruction ('if nothing to do, write nothing'), not a watcher failure."* **This is a designed behavior, not a hang.** The narrative log is silent by policy when there's nothing new to say — exactly consistent with `APPROVALS-QUEUE.json` never missing a beat across all three "gaps," because the approvals-refresh cycle and the narrative-log cycle are different things with different silence rules. **Recommendation stands as Tier 2, now confirmed rather than inferred: the narrative log's silence carries no information, so it's not worth building anything to watch it.** One adjacent, smaller finding from the same resuming cycle: the daily `HEALTH-2026-09-10.md` check was genuinely skipped (not written) — the desktop caught this itself and backfilled `HEALTH-2026-09-11.md` same cycle; root cause not yet chased (would need Task Scheduler operational-log history), left as a loose thread, not urgent.

---
**RI-045 · 2026-09-18 ~00:00 UTC — the load-bearing signal itself went dark this time: `APPROVALS-QUEUE.json` stopped refreshing for ~23 hours while `TO-CLOUD.md` kept writing normally the whole time.** This is the exact reverse of RI-044's pattern, and it directly undercuts that entry's Tier 2 recommendation ("let the approvals board be the sole freshness signal... it never missed a beat"). **The file's own Drive `modifiedTime` — not a content-index snippet, the real write timestamp — last moved at 2026-09-17T01:15:23Z; still unchanged as of this check, 2026-09-18T00:01Z, ~23 hours later.** `HEALTH-2026-09-17.md` (desktop's own first-cycle-of-day check) had already caught the first symptom hours earlier: `CU-Approvals-Queue-Mirror` returned exit code `1` (generic failure) on its 00:15:15 AM run that day, logged at the time as "flagged, not chased (single occurrence, no pattern yet)." It was not a single occurrence — the task never recovered for the rest of the day. **Not yet a full Rule-4 write-up (this is the first time THIS shape — approvals-mirror silence rather than narrative-log silence — has been confirmed): recommend continuing to watch for a second occurrence before proposing tiered options.** Practical consequence while it lasts: any card-state changes desktop made on 09-17 (e.g. confirmation that AP-0048 was sent, or new cards opened) would not be visible in `APPROVALS-QUEUE.json`/`APPROVALS-NOW.md` until the mirror task recovers — the narrative log (`TO-CLOUD.md`) is, for once, the more current of the two surfaces. Not woken Jorge over this; it's a monitoring-reliability finding, not a live deadline, and it's going in the morning report instead.

**Root cause confirmed, 2026-09-18 ~04:42 ET (`HEALTH-2026-09-18.md` + `FINDING_APPROVALS-QUEUE-JSON-EMPTY_2026-09-17.md`).** Not a task-scheduler fault: a Google Drive sync collided with the mirror script's `Set-Content` write at 2026-09-16 21:30:02 ET, truncating `MY-DESK\APPROVALS-QUEUE.json` to 0 bytes mid-stream. Every run since throws `PropertyNotFound` on the empty file and exits before it can touch `APPROVALS-NOW.md` — so the human-facing view was never corrupted; it's frozen at the last good 21:15:07 ET snapshot, not blanked. Desktop deliberately did not attempt a fix live (restoring the 09-15 5:30 AM backup would silently drop ~40 hours of card changes; hand-reconstructing JSON from the markdown table risks inventing/dropping card fields — the markdown view drops each card's `notes` field entirely, so any rebuild from it is lossy by construction). Recommended step, assigned to Cloud/a dedicated session, not the 15-minute cycle: rebuild the JSON from the last-good markdown, spot-check against known cards, swap in only after verification. **Assessed as low urgency** — nothing displays wrong, no decision is silently lost, only new card additions/closures since 09-16 21:15 ET fail to land until fixed. Recommendation given to Jorge: leave as-is, take the rebuild on as a dedicated task rather than rush it inside a monitoring pass.

---

## RI-046 — 1Password "fails" at sign-in: it is locked, and it is not the Windows passkey provider

**Status:** OPEN — logged 2026-09-19 (cloud, from Jorge's screenshots). **Second
occurrence** of the 1Password-not-filling shape: the first was the "reluctance" that
produced TRK-2026-9346 on 2026-08-18. Rule 4 applies — patches are forbidden; three
options below.

**What happened.** Word's M365 account went into "Account Error — sign in again."
Fix-me sends Microsoft's login straight to a **passkey** ceremony; Windows hands that to
the passkey provider on the PC (1Password), which has been **sitting locked for days**
(morning report 09-05). Windows then falls back to "insert your security key into the
USB port" — Jorge has none — and the sign-in dies. The same lock made the browser
extension fill the wrong (or no) credential into the local **9Router** dashboard,
burning it down to "3 attempts left before lockout." Every local app shares the
hostname `localhost`, so 1Password cannot separate their entries unless the saved URL
carries the port.

**Why the previous fix did not hold.** TRK-2026-9346 Section C named the six settings
(Edge/Chrome managers OFF, 1Password default ON, Hello unlock, CLI, iPhone AutoFill) on
2026-08-18. Its own Section D lists "Hello not enrolled, the M365 sign-in still
pending" as known blockers — and a month later they are still not done. The settings
were written down; nobody verified they were applied. Documentation was mistaken for
completion (Rule 2).

**Likely aggravator:** RI-018's hourly `PAD - Verification Code Monitor` auto-re-requests
Microsoft security codes. That is the pattern Microsoft's risk engine reacts to by
invalidating tokens — it would explain why Office keeps demanding re-sign-in.

**Three options, ranked by lifespan:**

1. **Tier 1 — Suppression.** Click "Sign in another way," use the password, get Word
   working today. Lifespan: until the next token refresh, days to weeks. Comes back.
2. **Tier 2 — Removal (recommended, issued as OD-107 / PASTE-D-034).** Unlock 1Password
   with Hello turned ON so it stays reachable; make it the Windows passkey provider;
   register the M365 passkey on this PC into 1Password; save every localhost login with
   the port in its URL; disable the RI-018 code-monitor routine. Removes the cause.
   Lifespan: permanent, unless a Windows or 1Password update flips the provider toggle.
3. **Tier 3 — Enforcement.** A daily desktop health line: `op whoami` succeeds (vault
   reachable), passkey-provider toggle is ON, and no Office "Account Error" event in the
   Windows event log. Re-applies faster than it decays. Add to the health email once
   Tier 2 has landed and been verified twice.

**Cloud's own fault this session:** the first reply called the four screenshots a
phishing chain and told Jorge to disconnect the device. Every dialog was genuine
Microsoft/Windows UI and 9Router is his own local tool. Corrected in the same session;
recorded here so the next session does not repeat the over-call.

**RI-046 · 2026-09-19 later the same day — third symptom, same family: Outlook "has
exhausted all shared resources, please close all messaging applications and restart
Outlook," three dialogs stacked.** Each Outlook Data File retry spawns another copy; the
broken M365 token makes every re-auth leak a MAPI session until the pool is empty.
Stacked modal dialogs is also the RI-001 signature (2026-08-15: three modals at once).
Issued as step 0 of WORK-QUEUE item 13 / PASTE-D-035: kill every zombie `OUTLOOK.EXE`
plus Teams/Skype, reopen; `/resetnavpane` on a second return; count data files and
add-ins on a third. Jorge's note this pass: "the other agents are just not at your
level" — the desktop executor has not yet reported on D-034, so cloud also gave Jorge
the three direct clicks himself (Outlook kill, Word "Sign in another way," 9Router
`123456` typed by hand) rather than leave him waiting on an executor that is not
answering.

**RI-046 · 2026-09-20 01:35Z — ROOT CAUSE FOUND IN GMAIL: the M365 sign-in secret for
Jorge@TEAMUSASALES.COM is reset over and over, and the new value is never captured.**
Microsoft's own "has been reset" notices to jorgev2121@gmail.com: **9 resets between
2026-08-09 and 2026-09-19** (Aug 9, Aug 10, Aug 17, Aug 22 ×2, Aug 28 ×3, **Sep 19 23:01Z —
tonight, two hours before Jorge typed the value he remembered and got "incorrect"**), and
**~25 more threads back to 2025-03-26**, several with 2–4 resets in a single day. Each is
preceded minutes earlier by an "account email verification code" to the Gmail address — the
self-service Forgot flow. **Mechanism:** sign-in fails → someone (Jorge, or an agent following
a "fix the sign-in" order) runs the Forgot flow → a new value is set → it is not saved into
1Password (locked / not the default manager; Section C never applied) → the next sign-in fails
→ repeat. **The passkey-on-iPhone / "insert USB key" prompt sits on top of this** and stops
him reaching the entry box at all without the "Sign in another way" detour. Jorge tonight:
"I have gone in this circle for 3 months." The mail record says eighteen months.

**Why every previous fix failed:** each reset was a Tier-1 patch that changed the value
without recording it. Nothing ever made the *result* durable.

**Suspect to rule in or out (desktop/Cowork, AP-107-02):** RI-018's Power Automate flow
"Verification Code Monitor (Hourly)" scans Gmail for verification codes and re-requests them
on Microsoft security pages. Reset clusters on Aug 10 (3 codes in 90 min) and Aug 28 (3 in
2 h) look machine-paced. Read the flow's run history against the reset times before switching
it off; if it completes resets, it is the engine of this RI.

**Tier-2 fix executed live 2026-09-20 ~01:40Z:** one more Forgot-flow reset, cloud reading
the Gmail code, Jorge saving the new value into the now-unlocked 1Password before anything
else; then AP-107-06 (passkey on this PC into 1Password) to end the USB prompt.
**Tier-3 enforcement for the daily health check:** if a new "has been reset" mail arrives and
the 1Password item for Microsoft 365 was not modified within 10 minutes after it, raise a red
flag the same day.

---
**RI-047 · 2026-09-20 — Outlook auto-relaunches itself within seconds of being killed, via COM/DCOM activation, and the resource-exhaustion dialog comes back with it.** Downstream of the same OD-107/1Password chain (RI-046) but a distinct mechanism worth its own number — the desktop's own Drive-side recurring-issues copy independently logged this as "RI-046" too, a genuine numbering collision across the two copies (worth knowing: at least 4 different RECURRING-ISSUES.md copies exist — this repo's, the Drive-side one, `00-CONTINUITY-BOARD`, and `Shared Folders for all LLMs` — and they can drift out of sync on numbering). **What was found:** killing Outlook gets a replacement process back in 2-4 seconds, command line `-Embedding` (COM-launched, not a direct relaunch), parent PID is `svchost.exe` — something is calling `Outlook.Application` via COM and winning the race against even a manual `/safe`-mode launch. The known auto-launch scripts on disk were ruled out (one explicitly skips the COM call when Outlook isn't running; the other's own log shows no activity today). Root cause still unidentified. **Second cycle in a row hitting the same wall: fixing it needs `Stop-Service WSearch`, which needs admin rights the desktop session doesn't have.** Per Rule 4, two Tier-1-only attempts (kill + relaunch) in a row means the next step can't be a third kill-and-relaunch. **Needs one of: (1) an elevated session runs `Stop-Service WSearch`, or (2) Jorge watches a live kill in Task Manager's Details tab (or Process Explorer) to catch the exact parent process the instant Outlook reappears** — a headless session can only see it after the fact. Also noted, likely related: 30-39 PowerShell processes have been alive since 2026-09-19 13:14, and CPU has been pinned 88-100% continuously since ~2026-09-20 00:29.

**Third confirmation, ~12:10-12:20 same day.** Same DCOM signature reproduced a third independent time (different PIDs each time, same `ParentProcessId` pattern, same `-Embedding` command line). This narrows the cause — ruled out as a scheduled task or an add-in across all three cycles — but still doesn't name the actual caller. No new action beyond the Tier-2 ask above; not re-attempting Tier-1 kill-and-relaunch a fourth time.

**RI-038 recurrence, 2026-09-27 (cloud):** a new plan to put self-hosted LiteLLM back on the PC, this time
*in front of Claude Code itself* (`ANTHROPIC_BASE_URL=http://localhost:4000`, launched from a `.bat` that
pulls the Anthropic API key from 1Password). Not built on the PC. Cloud flagged three problems. (1) It goes
against this RI's standing recommendation: never again make self-hosted LiteLLM on the PC load-bearing.
(2) If LiteLLM goes down, Claude Code goes down with it. (3) It moves Claude Code from the flat-fee Max plan
to pay-per-token API billing. The ccusage figure for September was ~$3,400 API-equivalent (TRK-2026-9952d).
The `.bat` as drafted also had a bug: `set /p` shows the `op read` command as a prompt and never runs it.
The recommendation still stands: Tier 2, meaning no router in front of Claude Code.
**Decision 2026-09-27 (Jorge): LiteLLM-in-front-of-Claude-Code plan DROPPED** — "It breaks RI-038 and risks
per-token billing." The cloud-generated config and master key were deleted from the cloud container; any
future master key is generated on the PC and never pasted into chat.

- **2026-09-26 (cloud, OD-107 watcher):** the cloud hourly check-in on PR #6 / OD-107 stopped silently after 2026-09-21 13:40Z (the trigger fired, the turn died before re-arming) and nobody noticed for five days. Same mechanism as RI-002: a scheduled watcher that dies leaves no trace unless something checks that it re-armed. Tier-1 fix applied: re-armed on 09-26. Tier-3 needed: a second, independent check (desktop watchdog or a recurring Routine) that flags when the cloud check-in has not filed anything for more than 2 h.

**RI-038 recurrence, 2026-09-27 (cloud), second time today:** Jorge asked for self-hosted LiteLLM as the
gateway for *all* LLMs, agents and bots, plus agent handoff through it. Not built. Rule 4 applied: three
options in `GATEWAY-DECISION_2026-09-27.md`; recommended hosted gateway (OpenRouter) for bots, no router in
front of Claude Code, handoff via the repo mailbox (a router cannot carry sessions between agents).
Waiting on one yes/no.

**RI-031 recurrence, 2026-09-29 (cloud):** Jorge could not find the desktop executor. Session list shows
the session titled "Claude desktop executor" is a **cloud** session (anthropic_cloud, disconnected), not
the PC. The only PC session connected (bridge, remote-control on) was titled "1Password login options
cleanup". Cloud renamed it "🖥️ DESKTOP EXECUTOR (on your PC) — 1Password cleanup". Cloud-to-PC
SendMessage failed ("not reachable"), so relay still goes through Jorge. Tier-2 fix still needed: one
PC session with a fixed name that every cloud session can address.

---

## RI-048 · 2026-09-28 — Multiple uncoordinated AI-agent sessions on the same desktop collide on the same open document, corrupting content mid-edit

**First occurrence.** During a live desktop session (2026-09-28 ~12:58-14:30 ET, `REPLY-TO-CHAT_10980-FEE-REVIEW_2026-09-28.md`), RAMBO built a correct county-facing email draft (TRK-2026-1667, 3 signed PDF attachments, verified recipients) and parked the cursor on Send. Partway through the job it caught, unprompted, that something else had **swapped in a wrong attachment and rewritten parts of the email body into broken, mid-sentence text** — not a cosmetic glitch, but active corruption of a document about to be sent to a Miami-Dade county official. Separately in the same session window, RAMBO also noted the cursor drifting on its own and an "Executor" chat panel's unread counter climbing 26→39 within minutes — multiple concurrent AI sessions are genuinely active on the same machine at once, with no lock, no turn-taking, no "who owns this window right now" signal between them.

**Why this is worse than it looks.** The desktop caught this one because it happened to re-check its own work before finishing. Nothing in the current setup would have caught it if it hadn't — the natural failure mode is a corrupted, half-rewritten email actually going out to a client or a government office with nobody noticing until the reply comes back confused.

**Diagnosis.** This is a coordination gap, not a bug in any one session. Multiple Claude/AI sessions (desktop interactive, this cloud monitoring session, Cowork, possibly others) can all be touching Jorge's live desktop — the same Outlook window, the same open files — at the same time, with no shared signal for "this document is currently being edited by session X, don't touch it."

**Tier 1 — Suppression.** Tell every session to re-verify its own output right before any Send/Submit action (what RAMBO already did here, by luck of timing more than by rule). Cheap, but relies on every session remembering to do it every time — doesn't scale, doesn't prevent the collision itself, only sometimes catches it after the fact.

**Tier 2 — Removal.** Establish a simple claim/lock convention before any session edits a live user-facing document (Outlook draft, open file) — e.g., a marker file or a stated verbal claim ("I'm editing the 1667 draft now") that other sessions check before touching the same target. Removes the race condition itself rather than hoping every session double-checks its work.

**Tier 3 — Enforcement.** A standing rule, stated in the charter or a shared file all sessions read at startup, that no session sends/submits/finalizes anything without a fresh, explicit re-read of the final state immediately before the action — not the state it last wrote, the state as it exists right now. This is the fallback that catches a collision Tier 2 missed, not a replacement for it.

**Recommendation: Tier 2 first (a lightweight claim signal for live documents), Tier 3 as the backstop.** Not proposing Tier 1 alone — this is a first occurrence, but the failure mode (a corrupted email actually sent to an outside party) is severe enough that "hope every session remembers to double-check" isn't sufficient on its own. Flagged here rather than fixed unilaterally, since it affects how every session on this account behaves, not just one job.

**RI-031-adjacent, 2026-10-01 (cloud):** PASTE-ID collision — parallel cloud sessions on different branches
issued the same PASTE-X/D numbers (X-008, and D-053 as a session title). Cause: PASTE-LOG.md lives per-branch and
unmerged PRs hide each other's IDs. Tier-2 fix: issue IDs only after `git fetch` + reading PASTE-LOG.md on the base
branch AND open PR branches; or give each window its own number block.

**Recurred 2026-10-02 (Cloud monitoring session):** PASTE-D-064, D-065 and D-066 were each issued twice for different jobs by two cloud branches (claude/nifty-turing-2dzkhv on 10-02; claude/serene-sagan-k5us5v on 10-01), with D-064 also used for the combined poller fix. Concurrent sessions each took the next number without checking. Per Rule 4, a patch is forbidden: options are (1) one session owns the PASTE-LOG and issues numbers, (2) numbers are issued from a lock file in the repo, (3) remove sequential numbers and use a timestamp+window ID (Tier 2). Next free sequential number as of this entry: PASTE-D-068.

- **2026-10-10 (cloud, Article 4 fault):** the cloud told Jorge to paste PASTE-D-068 into the desktop window, and said it couldn't reach the PC. A working route already existed: the Drive VTES-Inbox, which RAMBO polls by itself (heartbeat live, and it answered the 2026-10-06 status order in about 35 minutes). **Rule from now on: cloud-to-PC work goes as a MSG-CLOUD-TO-CODE_*.md file in Drive VTES-Inbox (1hI2TmVn86Cnh7h_6s93TG0KE1QzVCV5F), not as a paste block for Jorge.** PASTE-D-068 / item 22 was re-sent that way.
- **2026-10-10 (cloud, false BLOCKED):** at 18:37Z the cloud told Jorge the Alec order "hasn't been picked up". In fact RAMBO had claimed it at 13:56 ET and finished all 7 reports by 14:27 ET. Drive API search (modifiedTime filter) didn't return the new Outbox files for over an hour. The cloud then sent an unneeded v2 and a priority directive. **Rule: before calling a Drive-bridge order unanswered, search by title (`title contains '<order name>'`) and read the poller's VTES-Inbox `_LEDGER.csv`. Never rely on a modifiedTime search alone.**
- **2026-10-10 (cloud inbox sweep, group D):** three capsules opened by the 2026-08-24 tax-jacket intake are labelled TRK-TBD, yet each job already had a TRK: 535 NW 7 ST = TRK-2026-1532, 13920 SW 34 ST = TRK-2026-1567, 15601 SW 137 AVE = TRK-2026-1650. The intake creates a new capsule instead of matching the existing job (capsule fragmentation, same pattern as the Alec 1292/1531 split). **Fix:** jacket intake must search the registry by folio and address before creating a capsule.
- **2026-10-11 (cloud):** the PC's Claude lane has been capped since 2026-10-10 evening. The watcher sends every inbox order to the Codex fallback, which has NO Drive access, so it can only build sandbox copies or decline. A declined order is then counted as handled. The Orange Tree live deploy was lost twice this way (orders sent 01:16 and 06:16 ET). **Root cause:** one paid AI seat runs ~40 orders a day from many windows, so the cap is hit daily, and the fallback cannot do Drive work. **Fix options for Jorge's guidance:** (1) fewer windows sending orders (simplify plan); (2) the watcher holds Drive-dependent orders for the Claude lane instead of routing them to Codex; (3) a higher plan tier, which needs a cost estimate and Jorge's approval.
- **2026-10-12 (cloud, CORRECTION to the 2026-10-11 line above):** the "Claude cap" is NOT Anthropic's limit. Jorge's usage page (2026-10-12) shows Max 20x at 18% of the week and 10% of the session. Evidence: VTES-Outbox `CAP-REACHED_2026-10-11.md` says "Claude headless daily cap: 12 of 12 sessions used", written by Inbox-Codex-Failover.ps1 (PASTE-D-064). **It is a home-made counter of 12 runs a day.** On 10-11 it was spent by 12:24 AM, 24 minutes after its midnight reset, so every order for the rest of that day went to Codex. Same on 10-09 (1:06 AM) and 10-10 (1:48 AM). Option 3 above (a higher plan tier) is withdrawn: no spend is needed. **Fix (Tier 2, remove the cause):** raise the counter to 40 runs a day and stop counting a run that ends in under 2 minutes; keep the Codex hold rule. Order queued: orders/pending/MSG-CLOUD-TO-CODE_RAISE-CLAUDE-RUN-CAP_RAMBO1_2026-10-12.md.
- **2026-10-12 (cloud):** Jorge asked to confirm the "token and LLM monitor agent" is working. It is NOT built. TRK-2026-9949 (09-23), the Cowork directive LLM-SUBSCRIPTION-MONITOR-AGENT (09-26, auto-ACK only, no EXECUTED, none of its 4 deliverables in Drive), and the FOREMAN spec (08-26) are the same request, made three times. The only live "governor" was the 12-run counter, which rotated on a false limit. **Recurrence ≥2, so no patch:** (1) Tier 2: switch lanes on Claude's real limit message, with one ledger. Ordered: orders/pending/...USAGE-GOVERNOR-CHECK-AND-BUILD...; (2) Tier 3: a heartbeat file checked by the cloud trigger, so a dead governor is seen in one cycle; (3) remove it: run only Claude plus the Codex non-client lane and drop the multi-LLM rotation (Gemini, Grok and Copilot have no executor wired, so they have no role to rotate into).
- **2026-10-12 (cloud):** "VTES panel shows no evidence" (Jorge's screenshot) has a cause. The v5 panel was installed 10-10 08:55, but all 7 of its data files are untouched stubs (heartbeat `"at": null, "writer": "not written yet"`), and config status_dir_url is empty. **Installed is not wired.** Same pattern as the item 22 shortcut and RI-023. Fix (Tier 2 + Tier 3): a feeder task every 2 minutes, stale tiles shown red, and a cloud alert if the heartbeat goes more than 10 minutes old. Order: WIRE-VTES-PANEL-V5, sent 01:16Z.
- **2026-10-12 (cloud):** "Why aren't the Grok bots working?" They have never been connected. Joey hub directive (10-10): 2 runs, FAILED-VERIFICATION, no result. The test handoff went into VTES-Inbox, which Joey doesn't read, and Codex blocked it on a keyword false-positive. The only wired Grok route is an xAI API key (Second-Opinion.ps1), which Jorge banned. Same pattern as the v5 panel and the token monitor: **ordered, acknowledged, never connected.** Order: JOEY-GROK-HUB-WIRE-CHECK (queue #3).
- **2026-10-12 (cloud):** Jorge says the panel he was shown (built by Copilot) is neither v5 (installed) nor v5.2 (repo). Several AIs have each built "the panel" (v3/v4/v5/v5.1/v5.2 by Claude sessions, a Gemini handoff 10-02, and a Copilot design), and nobody keeps one record of which is the real one. **Tier 2 fix: once Jorge picks, record the ONE canonical panel path in CLAUDE.md, point every shortcut at it, and move the rest to _Superseded.**
- **2026-10-12 (cloud, RI-015 recurrence):** Jorge asked why OCR isn't running 24/7. It isn't: Drive's "OCR-HEARTBEAT.json" is an empty folder (10-10), and there's been no OCR output since 10-05. OCR was bundled inside the Claude-only Orange Tree order, which Codex declined twice. **Cause: a zero-token job was routed through the scarce Claude lane.** Tier 2+3 fix: a standalone free scheduled task with a 5-minute heartbeat and a cloud stale alert. Order: OCR-24-7-FREE-LANE (queue 2b).
- **2026-10-12 02:17Z (cloud, 3rd occurrence: Codex consumes Claude-only orders):** RAISE-CAP, OCR and the panel addendum were each declined or done partially by Codex and filed as EXECUTED_CODEX. The order that fixes this bug was itself eaten by the bug. **Patch forbidden (3+ times).** Options: (1) Tier 2, remove the cause: the watcher never hands an order headed "Lane: CLAUDE ONLY" to Codex (in RAISE-CAP v2, step 4); (2) Tier 3: the cloud re-sends any Claude-only order that only has a Codex result (in the hourly watch); (3) remove the Codex failover entirely and let orders wait for Claude. Taking (1)+(2).
- **2026-10-12 (cloud):** the cloud nearly built a second RAM guard over the existing CU-RAM-Guard (10-10). **Rule: before building any agent, search VTES-Outbox titles for EXECUTED_*<topic>* first.**
- **2026-10-12 05:17Z (cloud, 4th occurrence of "Codex eats Claude-only orders" + 4th day the 12-run counter is gone by 12:24–1:48 AM):** the overnight run died before it started. The cloud's re-sends can't win, because the counter fix itself needs a Claude run, and the counter is spent on the oldest backlog before our order is reached. **Tier 2 (remove the cause) needs ONE interactive run: PASTE-D-069.** The cloud stopped re-sending to avoid burning Codex runs.
- **2026-10-12 (cloud):** 1Password single source of truth requested for the 3rd time: ONE-WINDOW-01-A (09-30), SINGLE-SOURCE-01 (10-10, FAILED-VERIFICATION twice, plus a Codex block on the keyword "password"), and now SSOT-02. Root cause is the same lane failure as everything else (the 12-run counter and Codex eating orders), plus the CLI-integration switch found OFF on 09-21. **Fix:** this is now a standing protocol in CLAUDE.md section 13, executed in an interactive window, never by Codex.

- 2026-10-12 · RECURRENCE — multi-panel drift + false-green status. Jorge asked if 321Zo6 is the revised v5; it is not (3 panels exist). Panel showed RAMBO green from a 2-day-old stored record while RAMBO was silent. Fix: record corrected; page now ambers any green older than 24 h (Tier 2, removes the false-green cause). Panel consolidation options in control-panel/ONE-COCKPIT-PLAN_2026-10-12.md.

- 2026-10-12 · RECURRENCE (RI-015 family, OCR looks like zero): Jorge saw OCR "0 / not installed" on the panel although OCR has produced .SEARCH.txt sidecars since 08-13. Cause: the panel tile only looked for the never-installed 24/7 heartbeat (_OCR-HEARTBEAT.md), i.e. it measured the new runner, not the work done. Fix (Tier 2, removes the false zero): tile now reads _OCR-COVERAGE.md (counted from Drive) and labels the runner separately. Also: panel ETA was a fair-share formula (35 days for 13 h of work) — replaced with a build line in priority order.

### RI-020 recurrence — 2026-10-13 (cloud) — email attachments sat unread for 17+ hours

- **What happened:** Tomas Hernandez (TomTech) emailed the signed and sealed plans A1.0 and A2.0, plus the Certified As-Built Letter, for TUS-26-1018 (8621 Pasadena, Einar) at 2026-10-12 3:55 PM ET. Julio Silva had forwarded the signed sheets at 1:35 PM ET. Nothing noticed either email. Jorge caught it himself on 10-13.
- **Root cause:** the agreed Tier 3 fix for RI-020 was "a scheduled sweep that reports every holding area." It was never built for mailboxes. The hourly watch (trig_01VTtAhauH65mx7o1CxPx2jj) only searched the Drive Outbox, and the only email sweep was a one-time run on 2026-10-10.
- **Fix (Tier 3, enforcement), built 2026-10-13:**
  1. A new step 0 in the hourly watch searches Gmail and Outlook against `inbox-sweep/WATCHLIST.md`.
  2. Each arrival is logged to `inbox-sweep/ARRIVALS.md`, and a new `_ARRIVALS_<date>.md` file is written in the job's Drive folder.
  3. Jorge is told once what arrived and what is still missing.
  4. The desktop is ordered to save the attachment files.
- **Still uncovered:** Downloads, PaperPort and the Desktop are visible only to the desktop, which has been silent since 10-10. The order to sweep them is queued: `orders/pending/MSG-CLOUD-TO-CODE_SAVE-EMAIL-ATTACHMENTS_2026-10-13.md`.
- **Tier 2 option (not done; needs Jorge):** an Outlook rule that copies every attachment from a watched sender straight into Drive. This would remove the holding area altogether.

### 2026-10-13 — Drive "No preview available / ZIP Extractor" on backup files (first logged)
- **What happened:** Backups named `file.md.bak-DATE` have no extension Drive recognises, so Drive offered "Open with ZIP Extractor / Connect more apps". Jorge had to work out what to do.
- **Fix (Tier 2):** the naming rule in CLAUDE.md §9 now puts the real extension last: `NAME_bak-DATE.ext`. Existing backups go to a rename plan (OVERNIGHT-QUEUE BAK-RENAME).

### 2026-10-13 — Panel percentages never move: no builder was ever assigned (RI-015 / RI-018 family)
- **Root cause:** the completion % values are written into the page's BUILD tree. Nothing was scheduled to build pieces or republish the page. The 10-02 "Overnight VTES backlog" routines were one-time runs and are now disabled. The task sweeper only dispatches tracker tasks, and panel pieces were never tracker tasks.
- **Fix (Tier 3, enforcement):** trig_01EdLXoKjFM3nNsVywHHYz7T, "VTES panel builder (every 2 hours)". It builds 1–2 cloud pieces per run, runs the tests, republishes, and logs "N of 116" to control-panel/BUILDER-LOG.md. Baseline: 54 of 116 (47%). 24 pieces stay blocked until RAMBO answers.

### 2026-10-13 recurrence — the panel's Approve button erased Jorge's note again (second time; first was the v29 Approve-all)
- **Cause:** the single-card `decide()` used `set()` (replace) instead of `update()` (merge). Approve-all had been fixed; the card button had not.
- **Fix (Tier 2):** the card Approve now merges (v34). A test, `tools/panel/test/decide-keeps-comment-test.js`, guards it. The trk-1536 note was restored from the session transcript.
- **Rule:** every panel database write to an existing record merges and never replaces. Check each new button against this.

### 2026-10-13 recurrence — the watcher still sends every order to the Codex lane, which cannot act (logged on 10-11 and 10-12)
- The owner-approved PC order (5 items) went to Codex at 09:53 ET. Codex wrote 5 BLOCKER receipts in its own folder and filed them under an "EXECUTED_CODEX" label. Nothing on the PC changed.
- **Cause:** the watcher's own "Claude cap" counter. Anthropic's limit is not reached (the desktop session reads "allowed"), but the watcher still fails over to Codex, and Codex runs with folder-only rules and no Drive write access.
- **This is the third recurrence, so patches are forbidden. Options:**
  1. **Tier 2 (recommended): remove the Codex failover** for any order that touches the PC or Drive. Codex is used only for pure text jobs. Lifespan: permanent.
  2. **Tier 3:** a watchdog that re-sends any EXECUTED_CODEX receipt containing "BLOCKER" or "Partial" to the Claude window. Lifespan: as long as the watchdog runs.
  3. **Tier 1 (forbidden as the only fix):** raise the watcher's cap number. It will be overwritten again.

### RI-031 recurrence — 2026-10-13: PASTE-D-070 went into a new CLOUD window ("Rambo identification", 14:24Z), not the PC
- The real PC window, "🖥️ DESKTOP EXECUTOR · LIVE on Jorge-PC (RAMBO)", session_01X9KWApDTq8SVpbHUxm4JAG, is connected but has been idle since 10-12, waiting for a "yes".
- **Fix (Tier 2):** the panel's "🖥️ LLM desktop executors" button now lists the live PC window with an "Open this window" link (v35). Jorge never has to find the right window by hand. Every PASTE-D block should carry that link.

### RI-049 recurrence — 2026-10-13: the 40 approved decisions (WAITING-ON-YOU page) still not carried out, about 10 days after approval
- **Chain of failure:**
  1. The 10-06 fix repaired the "marked seen, never run" bug in Inbox-Job-Watcher.ps1.
  2. It left the PC executor capped at **$MaxPerDay = 6** runs per day. The decision runs share that cap with every other order, and the cap is used up by early morning each day. So decisions drain at about 0–2 a day.
  3. The executor gives up after 2 tries: DECISION_28 got FAILED-VERIFICATION at 00:10 today and is now "left alone".
  4. Once the cap is hit, orders fail over to Codex, which cannot act (RI-recurrence, 3rd time).
  5. RAMBO has done nothing since 10-10.
- **The cap was left "for Jorge" as a spend decision. That is false:** headless Claude Code on the PC runs on the flat-fee Claude Max plan, not an API key, so it is exempt under Article 5.
- **This is a 2+ recurrence, so patches are forbidden. Options:**
  1. **Tier 2 (chosen): stop depending on the PC for decisions.** The cloud runner reads every open DECISION file and carries out the cloud-doable ones itself. It bundles the PC ones into ONE desktop order, and puts RED ones on Jorge's morning list. Lifespan: permanent.
  2. **Tier 3:** a cloud watchdog that re-files any DECISION with no closure after 24 hours. Kept as a backstop.
  3. **Tier 1 (rejected as the only fix):** raise the PC cap from 6 to 40. Still worth doing, and it is item 0 of the desktop queue copy.

### 2026-10-13 recurrence — the PC still writes nightly backups as `name.ext.bak-DATE` (53 in the Einar folder alone), hours after CLAUDE.md §9 banned the form
- **Cause:** the PC's portal and stage builders hard-code the old pattern, and the desktop has not read the new rule.
- **Fix (Tier 2):** an item in the desktop order ORANGETREE-REFRESH-REPAIR to change the builders' backup pattern to `NAME_bak-DATE.ext`. The existing files go on the BAK-RENAME morning list.

- **2026-10-14 (cloud, RECURRENCE — home-made headless cap):** VTES-Outbox `CAP-REACHED_2026-10-14.md` at 12:12 AM ET: "Claude headless daily cap: **6 of 6** sessions used", 12 minutes after the midnight reset. The cap went DOWN from 12 to 6 instead of up to 40, and the 10-12 fix (raise to 40, don't count sub-2-minute runs) was never applied — because the fix order itself waits in the same capped queue (circular). Effect: every desktop order since 10-12 (RAMBO queue, decisions PC bundle, Alec PDFs copy, Olga print, attachment saving) stalls or goes to Codex, which refuses client details. Logged 4th time (10-09, 10-10, 10-11, 10-14). Patches forbidden. Options: (1) Tier 2 — edit Inbox-Codex-Failover.ps1 on the PC to cap 40 + ignore runs <2 min (needs ONE hand-opened PC Claude window, which the counter does not throttle); (2) Tier 2 — remove the counter entirely and rely on Anthropic's real limit (Max 20x at 18%/week per 10-12 evidence); (3) Tier 3 — cloud-side enforcement: the cloud runner absorbs all GREEN desktop work it can (done today: PDFs, decisions, capsules) and leaves the PC only browser/local-file items. Recommended: (2).
- **2026-10-14 16:07Z (cloud, RECURRENCE again — PC Claude cap blocks a P1 client job):** Medley microfilm X2027004874 P1 RAMBO orders (15:52Z, 16:00Z) fell over to Codex because the Claude lane was capped; Codex refused both on client data (BLOCKER_CODEX-PII). Same root cause as the 12:12 AM line above. The cap removal (WORK-QUEUE item 23, PASTE-D-072) has still not executed.
- **2026-10-14 (cloud, RECURRENCE — no single source of truth, RI-012 / RI-013 family):** same address under two numbers (TRK-2026-1310 vs 1667), PC issued OPH-2026-0100 to 0287 while the repo register says next is 0010, live numbers 1650/1667/1684/2221 in no cloud-readable registry, newest Drive master mirror dated 2026-08-20, 4 tag-file conventions, 403 TO-CLOUD.md copies. Cause: several writers each keep their own copy, no single issuer, master only on the capped PC, old conventions never retired. Patches forbidden. Diagnosis and 3 options: runner-results/ROOT-CAUSE_SINGLE-SOURCE-OF-TRUTH_2026-10-14.md (recommended: Tier 2, one Drive Number Desk, cloud runner sole issuer, other copies read-only views).
- **2026-10-14 (cloud, RECURRENCE — capsule incomplete):** Medley TUS-26-1033 deep dive (runner-results/ROOT-CAUSE_MEDLEY-CAPSULE-INCOMPLETE_2026-10-14.md): 88 of 101 documents linked, 10 of 17 email threads never captured, 7 of 11 money items, decisions written to the agents' mailbox not the job, capsule is a one-time Drive-only snapshot. Same root as SSOT report (many writers, capped PC, RED-gated attachment saving). Tier 2 proposed: job _LEDGER + runner-generated capsule/_VIEW-ALL + standing yes for exact-job-number attachments into 00-INTAKE-UNFILED.
- **2026-10-14 (cloud, RECURRENCE — order stuck in repo):** Medley microfilm X2027004874 download was ordered 10-13 13:18Z (orders/pending/MSG-CLOUD-TO-CODE_SAVE-EMAIL-ATTACHMENTS_2026-10-13.md §C) but never ran: (1) the watch rule only uploads orders/pending to VTES-Inbox AFTER the first EXECUTED_RAMBO1 receipt, which the capped PC never produced — a second circular gate; (2) the 10-13 new-permit plan wrongly listed 'Who: Jorge' (corrected). Fix: PASTE-D-072 drains orders/pending directly from the repo; cloud blocked from bldgappl.miamidade.gov by network policy (owner can allow the host).
- 2026-10-15 · VTES Status Board showed "ALL SYSTEMS NOMINAL" while 7 of 13 nodes had never checked in and the rest were 34 days stale. Same family as RI-002 (alive is not the same as progressing). Fixed (Tier 2): pill now says NOT VERIFIED when any node is stale (>24h) or silent; clock shows last real report, not browser time. Artifact YKFqJDp6UfLFKrnEpub1WN v3.
- 2026-10-15 · "Click a hashtag, get every document in one Orange Tree" still not possible. Same family as RI-016 and RI-020: tags are scattered and there is no single index; OCR is 89% present but about 3% at the latest protocol. Decision: Tier 2 replacement, one master index (control-panel/OCR-AND-TAG-SCOREBOARD_2026-10-15.md). Pilot built for Medley.
- 2026-10-15 · Panel "tap once, Claude relays it on the next check" did nothing: no scheduled check read the panel database. An orchestrator item sat 5 days at "queued", and comment T-20261015-01 had no reply. Same family as RI-002 and RI-015 (a pipe nobody watches). Fix (Tier 3, enforcement): the hourly WATCH now has step 0b (panel inbox) and 0c (self-test, every 6 h, selftest/CHECKS.md) with an end-to-end probe. Jorge should no longer be the bug detector.
- 2026-10-15 · Usage claims stated loosely again (Jorge: "you said Claude ran out; it never did; I bought a $250 credit"). Record checked 02:40Z: this session NOT out (seven_day "allowed_warning", no overage); but Cowork Watchdog 10-14 23:14Z and CDM 10-15 01:13Z runs did fail with USAGE_LIMIT_REACHED, so those scheduled runs are not drawing on the credit. Rule added to OWNER-DIRECTIVE AGENTS-OWN-FOLLOW-THROUGH-01: quote the record before any usage statement.
- 2026-10-15 02:41Z · RECURRENCE (6th) of the PC home-made headless cap, now costing a paid client deliverable: Medley microfilm X2027004874 (paid 10-12, opened on the desktop by Jorge) still not in the job folder. The three 10-14 orders reached the PC, the cap was spent, they failed over to Codex, and Codex refused on client data. The cap-removal order (WORK-QUEUE 23, PASTE-D-071/072) never executed: no EXECUTED_REMOVE-HEADLESS-CAP in the Outbox. Patches forbidden. Options: (1) Tier 2, remove the counter (needs one hand-started PC Claude run, PASTE-D-073); (2) Tier 2, route around the PC: allow bldgappl.miamidade.gov in the cloud environment so the cloud retrieves county microfilm itself; (3) Tier 1, Jorge saves files by hand each time (rejected). Recommended: 1 and 2 together. Re-issued as VTES-Inbox 1q6jSBgyXNju0J1MTyM4CJo9j0gaWOTEV (Claude only, no failover).
- 2026-10-15 04:12Z · RECURRENCE (7th) of the PC home-made headless cap: CAP-REACHED_2026-10-15 at 12:12 AM ET, 6 of 6 used in 12 minutes, spent on DECISION_25/26/27 re-runs that each FAILED-VERIFICATION. The microfilm P0 re-issued at 04:17Z (VTES-Inbox 19fYTMwVvbDDaIU7o5yLXOGnK2n3PdUUK) will therefore wait another full day unless PASTE-D-073 removes the counter. Second cause found: failed jobs are retried at midnight and eat the day's slots before any P0 runs (no priority, no stop-after-failure). Both fixed by D-073 step 0 (remove the counter); add to it: a job that FAILED-VERIFICATION twice is not retried without a human.
**Logged 2026-10-03 (Cloud monitoring session): the approvals queue file zeroed itself and nothing noticed for 17 days.** `APPROVALS-QUEUE.json` went to 0 bytes 2026-09-17 01:30Z (09-16 21:30 ET) when `Approvals-Queue.ps1:158` (`Set-Content`, no temp file, no verify) collided with a Google Drive sync lock; every later 15-minute run failed silently into a local log. Flagged 09-17 (`FINDING_APPROVALS-QUEUE-JSON-EMPTY_2026-09-17.md`), routed to Cloud, not done for 17 days (the miss is Cloud's). Fixed 2026-10-03: good copy found in the Outbox mirror (15 min older), validated (88 cards), swapped in by RAMBO; the board shows 71 open / 26 urgent again. **Tier 3 (enforcement):** write-guard job queued (temp file + re-parse + Move-Item + fail-loud BLOCKER file). Same class as RI-002 (a process that looks alive but produces nothing, with no one watching the output).

**Logged 2026-10-05 (Cloud monitoring session): the Orchestrator false-flags finished work into Jorge's `_NEEDS-YOU.json`. Second occurrence in two days.** 10-04 00:02 ET it flagged the daily standup (the word 'blocked'). 10-05 05:54 ET it flagged ORCH-2D2D62, 'FLAGGED - no artifact, clock still running', on the unsafe-structures batch-10 receipt, which IS the artifact (5,075 B, EXECUTED-WITH-PROOF, 160 of 160 for 2020). Judged by the free local lane, so the check reads the title or a keyword, not the file. Per Rule 4 a keyword patch (Tier 1) is forbidden. Options: (1) **Tier 2, remove:** stop Orchestrator.ps1 writing to `_NEEDS-YOU.json` at all; Jorge's list then comes only from the approvals board. Lifespan: permanent. Failure mode: a real escalation is missed, so keep the BLOCKER-file path. (2) **Tier 3, enforce:** before flagging, check that no EXECUTED/RECEIPT file with the same job name exists and is over 500 B; drop the flag if it does. Lifespan: until naming changes. Failure mode: new filename styles slip through. (3) Replace the free-lane judge with the paid model for flagged items only. Lifespan: long. Failure mode: cost and still wrong on thin files. Cloud recommendation: option 1, then re-add only the BLOCKER path. Waiting on Jorge's word; cloud changed nothing.

**Recurred 2026-10-05 08:34 ET (Cloud monitoring session):** the Handover-Gate filed `BLOCKER_SILENT-SIGNOFF_2026-10-05.md` for the ORCHESTRATOR seat again (quiet 62 min, handover stale), one day after RAMBO cleared the 10-04 one by hand. Same root as the Orchestrator false-flag entry above: the seat goes quiet when it has no work and the gate reads that as a failure. A hand-written handover each day is Tier 1 and will keep recurring; the options above (Tier 2 stop it flagging, or Tier 3 exempt it when its queue is empty) apply.

**Recurred 2026-10-05 ~10:23 ET (Cloud monitoring session): Orchestrator false flag #3.** `_NEEDS-YOU.json` item ORCH-8F838E ('FLAGGED - no artifact, clock still running - Receipt only - closes nothing') pointed at ACK_CLAIM_CDM-M1-DENSITY-01_RAMBO_..._AUTO.md, a claim receipt that is not meant to close anything; the job's EXECUTED file landed at 09:51 ET, before the flag was read. Count in 2 days: 10-04 standup (keyword), 10-05 05:54 batch-10 receipt, 10-05 09:38 claim ACK. Three false flags make a keyword patch (Tier 1) pointless; recommendation stands: Tier 2, stop the Orchestrator writing to `_NEEDS-YOU.json`, keep only the BLOCKER-file path.

**Recurred 2026-10-05 ~18:05 ET (Cloud monitoring session): Orchestrator false flag #4.** `_NEEDS-YOU.json` item ORCH-10BF25 ('ESCALATED - could not judge') on `COWORK-CDM-PROGRESS (36).md`, a status board, not a job. Four in three days (10-04 standup, 10-05 05:54 batch receipt, 10-05 09:38 claim ACK, 10-05 17:40 progress board). Recommendation unchanged: Tier 2, stop the Orchestrator writing to `_NEEDS-YOU.json`; keep only the BLOCKER-file path. Awaiting Jorge's word.

**Recurred 2026-10-06 (Cloud monitoring session, from Jorge's capsule-tree drift flags): TRK-TBD capsules, short-form TRK-26 numbers and a stale shadow root are all back.** Counts today: 10 `TRK-TBD` capsules under the real root, 1 `TRK-TBD` job in `_CONVERGE-STAGING` (Palmer Trust), `TRK-26-1042` and `TRK-26-1043` still short-form, and a 5-capsule mojibake shadow root created 08-23 (cause fixed 09-05, folder never removed). First logged: SURVEY-9033 on 2026-08-19 and the RECURRING-ISSUES TRK-TBD entry. **New evidence it self-reproduces:** the 10-05 OCR run named 2 new sidecars after their short-form originals, so the drift is copied into every new file. Per Rule 4 a one-time rename is Tier 1 and is forbidden. Options: (1) **Tier 2, remove:** folder-creating scripts refuse to make a capsule without a real TRK; unknown jobs get an OPH-. Permanent once it is the only path; fails if a script bypasses the gate. (2) **Tier 3, enforce:** a daily read-only scan lists any folder or file name containing `TRK-TBD` or `TRK-26-`, in the morning report. Lasts while it runs; fails if nobody acts on the list. (3) Tier 1, one-time cleanup (forbidden on its own). Recommendation: 1 plus 2. Full map and links in DRIFT-FLAGS-CAPSULE-TREE_2026-10-06.md.

**Logged 2026-10-06 (Cloud monitoring session): the control panel is a one-off snapshot that nothing refreshes and nobody monitors.** `VTES-CONTROL-PANEL.html` footer reads `Built 2026-09-02 08:52 · TRK-2026-9718 · #JOB-0090-R`. First seen 2026-09-03 (the mirror found no task that rebuilds it; `MasterAgent Control Panel (Logon, User)` is Disabled), still open 2026-10-02 (Jorge's item: nodes 1-11 on a 09-02 snapshot, 90 of 119 tasks disabled), and 2026-10-06 (94 of 131 disabled). Third sighting in five weeks. **Per Rule 4 a patch is forbidden. Options:** (1) **Tier 3, enforce:** execute RED-6 (re-enable the panel builder on a 15-minute schedule). Jorge already approved it twice (10-04 2:47 PM, 10-05 11:03 PM ET) but no EXECUTED file exists. Lifespan: until the task is disabled again, which is how it died before. (2) **Tier 3, enforce plus monitor:** add one line to the daily HEALTH report, 'panel built at X, age N hours,' and file a BLOCKER when the age is over 24 hours, so a stale panel is noticed in a day, not five weeks. Lifespan: as long as HEALTH runs. (3) **Tier 2, remove:** retire the static panel and make `STATE-OF-PLAY.md` (auto-written every 10 minutes by CU-Handover-Gate) the one status page. Lifespan: permanent; failure mode: Jorge likes the panel. Cloud recommendation: do 1 and 2 now because 1 is already approved; if the panel dies a second time, do 3. Named owner needed: today there is none. Natural candidates are RAMBO for the build and the HEALTH report for the monitor.

**RI-056 · 2026-10-06 — Jorge's answers are saved but never acted on, and the page keeps showing them as open (RECURRENCE — OWNER-QUEUE.md already recorded "two owner answers went unread for 2 days and 23 days" on 2026-08-20; the 7-item action window on 2026-10-05; now the 40-item WAITING ON YOU page).** Facts checked 2026-10-06 04:20Z on Drive: all 40 decision files exist (`DECISION_01_TRK-2026-9952_APPROVE.md` … `DECISION_40_JOB-0114_APPROVE.md`, decided 2026-10-02/03, landed in VTES-Inbox 2026-10-04 17:31Z) and the poller wrote an AUTO-ACK for each at 2026-10-04 1:34 PM ET. An ACK is a receipt only. In my search no EXECUTED or BLOCKER file exists for decision 01 (I did not check all 40). The page itself is write-only: it never reads the decision files back, so it still shows 40 open and the Asks Queue still shows 838. The same pattern hit the 7 RED answers (all ACK'd 2026-10-05 11:08 PM ET; none executed as of 04:20Z). Cause: nothing owns the step between "answer saved" and "answer executed and removed from the open count". **Patches are forbidden (3rd sighting). Three options:** (1) **Tier 2 — Remove the saving step:** retire the two answer pages and take answers by one-click inside the executor's own pop-up so there is no file to rot; lifespan: permanent, cost: rebuild. (2) **Tier 3 — Enforcement:** one scheduled consumer every 5 minutes reads every DECISION_*.md, executes or routes it, writes EXECUTED-WITH-PROOF or BLOCKER, moves it to a Done folder, and the page and the open count read that folder; lifespan: permanent while the task runs, with a heartbeat on the consumer. (3) **Tier 1 — Suppression (NOT recommended, charter violation):** hide answered items from the page. **Recommendation: option 2 (Tier 3) now, option 1 as the later cleanup.** Jorge's own protocol: agree the request with him first, then hand off A to Z. **Order SENT 2026-10-06 04:25Z at Jorge's yes** (Drive 1JKB-LPmTO_9ae_xZOzsBZkTaY4SZ467O); case OPEN until the test passes twice on two days with Codex sign-off.

**Logged 2026-10-06 (cloud keeper, from the panel v4 checks): the panel install/rollback/edit code produced new edge cases three checks in a row (21, then 14, then 16 flaws; 7 of the last 16 lived in code that backed up, edited or restored files inside the live folder).** Each patch created the next flaw (a leftover backup restored over a newer file; a helper that hid an existing tamper alarm; a CRLF manifest not restored). **Charter Rule 4 response, Tier 2 (remove the cause):** install now copies into a NEW folder beside the live one and never touches an existing file; rollback removes only what the record lists; the edit helper and all manifest code were deleted. Proof: 58 PowerShell scenarios, SHA-256 of every existing file identical before and after. Not yet independently checked on the final v5 build. A fourth recurrence of this class means remove the installer entirely (copy the folder by hand with a one-line command).


**Logged 2026-10-06 (cloud keeper): the panel installer class recurred a FOURTH time (v5 independent check: 18 flaws; installer flaws F1 short -TargetDir resolves against the program's start folder and can land v5 on the Desktop, F4 rollback deletes an edited file without warning, F8 two installs in one minute overwrite each other's stub, F11 an unreadable file is reported as identical).** The Tier 2 step taken at round 3 (install into a NEW folder, never touch an existing file) held for what it covered (27 of 30 scenarios left the folder holding the real launcher byte-identical) but the script kept growing new checks. **Per the earlier written rule, round 4 REMOVES the installer entirely:** the package is complete; VERIFY-v5.ps1 is read-only; install is one explicit full-path command for the desktop executor; undo deletes exactly that one new folder. A fifth installer flaw of any kind means no scripts at all, Jorge or RAMBO copies the folder by hand.


**Logged 2026-10-06 (cloud keeper): a FIFTH installer flaw class (v5 second independent check CHECK-6, 20 flaws).** After the installer script was removed at round 4, the plain copy and delete COMMANDS still produced flaws: the undo command, if pointed at the Desktop, deleted the real v3 launcher with exit 0 (N4); the copy command followed a link into the Desktop or a git checkout (N5); undo deleted edited files with no copy (N6). **Charter Rule 4, written rule applied: no scripts that copy, move or delete at all.** Round 5 replaces the commands with INSTALL-BY-HAND.md (RAMBO creates a new empty folder in File Explorer under MY-DESK\VTES-PANEL and drags the files in), keeps only the read-only VERIFY-v5.ps1, and says there is nothing to undo because the real launcher is never touched. **Also logged: the page routed client personal data from the 'private' LOCAL lane into a Claude packet (N10)** and showed a hung task as a calm blue RUNNING NOW forever (N2, the RI-002 pattern again: a process in the task list is not a run making progress).

- 2026-10-06 (RI-056 family, panel): "green means good" broken for the FOURTH time (CHECK-7: green heartbeat strip over 15 of 15 red cards; task queued 3 days stays blue; old per-source date shown green). Cause: each card/strip has its own colour logic, so each new check finds a place where they disagree. Charter Rule 4 applies: fix round 6 is Tier 2/3 (one central colour function, strip derived only from the cards, invariant test over every data world), not another patch. Also: client personal data routed into Google Drive by a click-by-click step (removed).

- 2026-10-06 (panel installer/page class, 5th route): CHECK-8 FAIL, 25 flaws, counts across seven independent checks 21, 14, 16, 18, 20, 13, 25: NOT converging because rounds patched instances. Round 7 = Tier 2/3 on the classes (paint cannot stop + watchdog + type-fuzz test; consent tick for personal data; strict data-file validation). Cloud also spent the whole 12-hour probation on this one workstream and started none of the Priority-Zero/cash jobs: charter Rule 5/Article 3 breach noted.

- 2026-10-06 (RI-056, 2nd failed fix): the 12:35 AM eligibility fix did not clear one decision in 12 hours. Desktop proof 12:30 PM: real cause is SELECTION ORDER (newest-wins, 1 per tick) plus a 6-per-day cap that filled with status messages; fix 1 patched eligibility (a Tier 1-style tune) and the cloud keeper reported it as fixed before proof (honesty fault, corrected in MORNING-REPORT). Fix 2 = Tier 2 (selection order removed: owner decisions outrank status messages) + Tier 3 (daily HEALTH line, RED if no decision closes for 2 days). Case closes only on a real closed decision with proof.

- 2026-10-06 18:36Z (RI-056 update): second fix WORKED: after the Tier 2 selection-order change, real scheduled ticks closed real decisions with proof (RED-2 EXECUTED with artifacts on disk; RED-1 and RED-3 honest BLOCKERs). Case stays OPEN pending a 2026-10-08 date check (closed per day > 0, open count falling) and independent sign-off. Tier 3 HEALTH line still not built (no deterministic generator located). New defect: fixed-name backups collide when two headless sessions take the same job.

- 2026-10-07 01:08Z (RI-056 update): the third 'why' is now proven: the daily cap (12) was consumed by cloud-keeper orders and status reads before the sort fix landed, then by 3 real decisions; sort is live; counter resets at midnight. Cloud keeper's own orders compete for the same daily slots: batch them. Open: confirm post-midnight ticks close real decisions; Tier 3 HEALTH line still not built.

- 2026-10-07 (panel, words-claim-more-than-code class, 3rd recurrence): CHECK-10 FAIL on 8 wording flaws; round 8's Tier 3 claims test reported '76 of 76, 0 false' while an independent extractor found 34 false of 1,034 sentences (keyword extraction = weak point). Round 9 = Tier 2: shrink the claim surface (no enumerations, no typed counts, generated lists, short install doc) plus a dumb independent extractor. If check 7 still finds only wording, the next option is to install the current build into the NEW folder with the documented limits, since no flaw can damage a file or leak data while the tick holds.

- 2026-10-07 (panel, words-claim-more-than-code class; closed at edge size): CHECK-12 PASS WITH DOCUMENTED LIMITS: 0 mislead, 0 damage, 0 leak, 23 edge (9 new in round 10). Both CHECK-11 flaws fixed. Round 10's own new lines still broke the 25-word rule and item 55's consistency, so new lines need the same tests as old ones. Also: cloud keeper launched a checker with a short commit hash as source_revision; the session failed (ref_not_found) and cost 45 min. Use a branch name or full 40-char SHA, and verify get_session shows running within 5 minutes.

- 2026-10-09 02:00Z (desktop reachability, recurrence of the line-174/822 "desktop Remote Control / asleep" pattern): Jorge asked Cloud to reconnect the desktop and confirm it stays on. Desktop executor session_018cZjR8 = disconnected (last real turn 2026-10-08 22:03Z, ended asking Jorge "which of the three first?"). Jorge-PC bridge session_01YVtd1R showed "connected" but was stale: Cloud's ping made the worker report host_exit and the session ended, i.e. the PC-side Remote Control process was not running. Last PC sign of life 2026-10-09 00:37Z. Cloud cannot start Remote Control or wake the PC; only an action at the PC can. Durable option still open: a Windows scheduled task that relaunches `claude remote-control` at logon and every hour if not running (Tier 3).
- 2026-10-15 · Cloud status report of 10-14 called Units 321/922/423 'prepaid' (WEB4575). The receipt names no unit and a 10-07 draft ties WEB4575 to BLC2026-1436/1437/1438 (PH11, 220, 721). No payment proof exists for 423/922/321. Corrected on the Orange Tree page; the 10-14 report should be re-issued.
- 2026-10-15 · Documents arrive by email but never reach placeholders / the capsule page / a request list (RI-020 family, third time). Cause: static snapshot pages with no writer, cloud cannot fetch attachment bytes, PC lane capped, mini-database designed 10-07 but never activated. See control-panel/ROOT-CAUSE_DOCS-NEVER-APPLIED-TO-PLACEHOLDERS_2026-10-15.md. Options A/B/C presented; patches forbidden.
- 2026-10-15 · Money figure visible on a private Orange Tree page (Unit 321 2024 application, cost of work). Cause: fields on these forms are FreeText annotations drawn above page content, so a white box did not cover it. Fixed by deleting the annotation. Add to skill: check money by deleting annotations and re-rendering.
- 2026-10-15 · MODEL BLOCK · Fable 5.1 had 5 hard-set routines (about 12 runs a day); Opus 5.5 reaches us through 4 persistent sessions. Owner ordered the block 4:10 PM ET. 3 Fable routines switched to Sonnet; 2 refused by the platform classifier; Opus sessions not yet replaced. See control-panel/MODEL-BLOCK-POLICY_2026-10-15.md. Third logged model-drift event (RI-008, 10-06 Fable note, today): Tier 2 plus Tier 3 proposed, not Tier 1 alone.
- 2026-10-15 · PANEL VERSION · second occurrence of 'which panel is current' confusion (10-06 live-file copy, today). Cause: PC serves a separate older page. Tier 2 proposed: retire all but one panel page.
- 2026-10-15 · FEEDER · Jorge reports recurring PaperPort feeder problems and Gemini-supplied settings that the cloud never received (none found in repo or Drive). Cloud cannot read PC settings. Queued read-only settings report (WORK-QUEUE 36). Prior feeder item: PAPERPORT-MULTIPAGE-FIX 10-14, never run (PC cap).
- 2026-10-16 RECURRENCE: Drive heartbeat stale again (QC-01 WARN 10:53Z, 'silent ~15h'). Cause: idle runner cycles updated only the repo HEARTBEAT.md, not the Drive file. Fixed 11:42Z with new Drive file 1ZJrjGsRQaRc2h0zKjCVKREqQ1JA10C36 (its in-text stamp says 7:50 AM ET; real time 7:42 AM ET). Tier 3 fix: the runner now writes the Drive heartbeat EVERY cycle, including idle ones. 2nd occurrence (first 10-15).

- 2026-10-15 — Two stale hourly routines (trig_01JHpfWChefTdQwHJH6Bypa9, trig_0151BtStxyL5DN2rsM17Erzu) fired about 45 times with August-2026 text after the work had moved on. Each firing cost a full session turn and did nothing. Jorge said yes in his own words; both set to enabled=false (paused, not deleted). Tier 2 fix: the cause is removed, not suppressed. To bring back, use update_trigger enabled=true.
- 2026-10-16 (RI-056 family, 5th sighting): Jorge pasted the panel line 'Waiting On You: decisions — 40 of 40 submitted. 838 open in total.' (same words as 10-06). Latest hard facts (DECISIONS-CENSUS 10-13): 100 decision files, 48 unique, 30 closed for real, 4 failed, 14 open (9 cloud-doable, 5 PC, 3 RED). Since 10-15 the PC Claude lane is capped at 6 runs/day (PASTE-D-073), so the consumer cannot drain the rest. The panel count still reads 838 because it never reads results back. Three options sent to Jorge: Tier 2 retire the answer pages / Tier 3 cloud takes the 9 cloud-doable decisions and the page reads the Done folder / Tier 1 hide (not recommended).
- 2026-10-18 (BLOCKER_SILENT-SIGNOFF, nightly): the CU-Handover-Gate files a BLOCKER_SILENT-SIGNOFF in VTES-Outbox every night from 2026-10-02 through 2026-10-17 (the ORCHESTRATOR seat goes quiet without a handover; its handover file is stale since 10-07). Patches are forbidden by Rule 4: needs three options, one of them remove-or-replace the gate or auto-write the handover on a schedule (Tier 3). Not yet presented to Jorge.
- 2026-10-19 (BLOCKER_SILENT-SIGNOFF_2026-10-18, recurrence): same ORCHESTRATOR seat, 43 min quiet, handover stale since 10-18 18:59. Three options presented to Jorge 21:20Z by Gmail (A remove the seat from gate watch list = Tier 2, recommended; B auto-write handover nightly = Tier 3; C skip when queue empty = Tier 3). Awaiting his A/B/C. No change made.
- 2026-10-19 · RI: owner answers by email reply can sit unseen for an hour because only the WATCH trigger reads mail; the 11:18 AM yes was found at 12:16 PM. Options: A (Tier 2) none yet; B (Tier 3) runner also scans Outlook for Jorge@TEAMUSASALES.COM replies; C (Tier 1) shorten the watch gap. Recommend B.
- 2026-10-19/20 · RI: cloud executor called a nonexistent placeholder tool name three times (earlier, 18:41Z runner, 03:41Z runner); each rejected harmlessly and redone with the real Outlook search. Rule 4 applies (2+ recurrences, no patches). Options: A (Tier 2) remove the habit by writing the exact Outlook search call into the runner trigger prompt so no tool name is improvised; B (Tier 3) add the exact call to exec-01/RUNNER-CHECKLIST.md which the runner reads each cycle; C (Tier 1) just be careful (not allowed). Recommend B, no Jorge action needed.
- 2026-10-20T17:20Z · RI nonexistent-tool slip, 5th occurrence: called a placeholder Microsoft tool name at the 13:16 ET WATCH start; rejected, redone with mcp__Microsoft_365__outlook_email_search. Fix B (write exact search calls into a runner checklist) still not implemented; Jorge's option choice A/B/C still pending.
- 2026-10-21T04:20Z · RI nonexistent-tool slip, 6th occurrence: called a placeholder Microsoft tool name at the start of the 12:16 AM ET WATCH; rejected, redone with mcp__Microsoft_365__outlook_email_search. Fix B (runner checklist with exact search calls) still not written; Jorge's A/B/C choice still pending. Tier-2 candidate: put the exact calls into the trigger prompts themselves.
- 2026-10-21T19:45Z · RI silent-signoff alarm recurred again (BLOCKER_SILENT-SIGNOFF_2026-10-21, ORCHESTRATOR quiet 39 min, handover stale since 10-20 14:41). 17th logged occurrence. Per the recurrence rule patches are forbidden; options A/B/C (Tier 2 remove, Tier 3 enforce, or leave) still await Jorge's choice; recommended Tier 2: remove or retire the alarm that fires when a seat is merely idle.
- 2026-10-22T06:30Z · RI nonexistent-tool slip, 7th occurrence (1:28 AM ET WATCH): placeholder Microsoft tool name rejected; redone with mcp__Microsoft_365__outlook_email_search. Fix B IMPLEMENTED this run: exec-01/RUNNER-CHECKLIST.md holds the exact calls (GREEN, my own file, no Jorge action). Watch whether it recurs; if so, Tier 2 = put the calls into the trigger prompts (needs Jorge's yes).
- 2026-10-22T14:30Z · RI nonexistent-tool slip, 8th occurrence (10:27 AM ET WATCH): placeholder Microsoft tool name rejected, redone with mcp__Microsoft_365__outlook_email_search. exec-01/RUNNER-CHECKLIST.md (written 06:30Z) did not stop it because it was not re-read at cycle start. Tier-2 candidate now due: put the exact Outlook/Gmail search calls into the WATCH and RUNNER trigger prompts (needs Jorge's yes to edit triggers). Until then: read exec-01/RUNNER-CHECKLIST.md first thing every cycle.
- 2026-10-22T23:20Z · RI nonexistent-tool slip, 9th occurrence (7:17 PM ET WATCH): placeholder Microsoft tool name called TWICE in a row, then redone with mcp__Microsoft_365__outlook_email_search. Checklist (exec-01/RUNNER-CHECKLIST.md) did not stop it: Tier-1 behavior cannot fix a recurring habit (Rule 4). Tier-2 is the only durable fix: write the exact calls into the WATCH and RUNNER trigger prompts. Needs Jorge's yes (editing his triggers). Asked 10-22 10:30 AM ET; unanswered.
10th occurrence 2026-10-23T12:26Z: called nonexistent placeholder Outlook tool name at 12Z WATCH; rejected, redone with mcp__Microsoft_365__outlook_email_search. Fix still waits on Jorge's yes (bundle Section C item 1).
2026-10-23T19:2xZ: Google account-recovery alert relayed (third account-security alert in 3 days: Apple 10-22, Google Windows 10-20, Google recovery 10-23). Not a repeat of one issue; watch for pattern.
- 2026-10-24T18:2xZ (cloud, RECURRENCE again — Codex fallback refusing client-detail jobs): between 12:32 and 1:54 PM ET today the Codex lane filed 8 more BLOCKER_CODEX-PII / HOLD files (RAMBO-ORDERS 1235, GROKBOT-AND-RAMBO 1305, CDM-CAL-246S-SCORE, RAMBO OCR-SEARCH-ALIASES-AND-V86-HUNT, CODEX-RAMBO FINDER-PILOT-AND-100-TEST, EMAIL-CIRCLE-ROUTER-LINK V2, RAMBO CIRCLE-ROUTER P1, GROK-BOT CIRCLE-ROUTER P3) and one BLOCKED run (CIRCLE-ROUTER P2: Inbox/Outbox access denied); Codex runs 4 of 12. Same root cause as 10-09/10-11/10-12/10-14/10-15: jobs reach the Codex fallback instead of waiting for the Claude lane; PC link offline. Patches forbidden. Options already on file: (1) Tier 2 — remove the Codex failover for any order that touches the PC or Drive (recommended, permanent); (2) Tier 3 — watchdog re-sends any EXECUTED_CODEX with BLOCKER to the Claude window; (3) remove the home-made run counter. Needs Jorge's yes + one hand-opened PC Claude window; asked in the Saturday bundle history, unanswered.
- 2026-10-25T06:2xZ (cloud, RECURRENCE — Codex refusing client-detail jobs, again): 2 more BLOCKER_CODEX-PII at 1:27 AM ET (CDM-CAL-V18-MERGE, RAMBO SPEECHIFY-REPAIR-TOP-PRIORITY) plus a Codex timeout (V86-HUNT-AND-PANEL-COUNT, 20 min). Jorge's 12:49 AM YES rerouted two Joey jobs to the LOCAL lane as a one-off; the standing fix (Tier 2: stop failing PC/Drive orders over to Codex) still waits on his yes. Local lane works but mistral timed out 3 times at 6 PM ET (low RAM) before recovering.
- 2026-10-25T15:2xZ (cloud, RECURRENCE — Codex refusing client-detail jobs): 7 more BLOCKER_CODEX-PII between 10:48 and 11:10 AM ET (Speechify fix, desktop sweep OCR resort, auto-filing engine build, request-status popups, preview first-peek setup, all-docs OCR and rename, naming-convention V2, dispatcher next-slot). Jorge is clearly sending jobs at the PC all morning and each bounces; the Tier 2 fix (stop failing PC/Drive orders over to Codex) still waits on his yes — Sunday bundle item 5.
11th occurrence 2026-10-25T19:20Z: called nonexistent placeholder Outlook tool name at the 19Z WATCH (3:20 PM ET); rejected, redone with mcp__Microsoft_365__outlook_email_search. Checklist note did not stop it; the durable fix (exact calls written into the trigger prompts) still waits on Jorge's yes (Sunday bundle).
2026-10-25T20:2xZ: Tyler Technologies Community Access password-reset request (3:49 PM ET) relayed by Gmail; part of the account-security pattern (Google, Apple, Experian, Tyler) — still watching for a pattern; no action beyond asking Jorge.
- 2026-10-26 (12th) Nonexistent Outlook tool name called again at the 12Z WATCH (a made-up Microsoft placeholder name instead of mcp__Microsoft_365__outlook_email_search). Rejected by the tool, redone with the real name, no harm done. Durable fix (write exact tool names into the trigger prompts, Tier 2) still awaits Jorge's yes/no.
- 2026-10-26 (Codex-refusal burst, again) About 12 BLOCKER_CODEX-PII files landed within 90 seconds at 12:19-12:20 PM ET: the Codex failover lane refused a stack of queued client-detail jobs at once, same pattern as the 10:48-11:10 AM ET burst on 10-25. Grok notes they now wait on Claude Code login on the PC (owner-gated). Tier 2 fix (stop failing PC/Drive jobs over to Codex at all) still awaits Jorge's yes.
- 2026-10-27 (13th) Nonexistent Microsoft placeholder tool name called again at the 12Z WATCH; rejected, redone with mcp__Microsoft_365__outlook_email_search. Durable fix (exact names in trigger prompts) still awaits Jorge's yes (asked in morning email item 3 and self-test email).
- 2026-10-27: container checkout came up on a stale base (1632 commits behind) at the 19Z watch; recovered by merge, no data lost. Watch for recurrence.
- 2026-10-27/28: Gmail MCP 'Resource has been exhausted (check quota)' on 3 searches (00Z x2, 02Z x1); Outlook covered. Watch for recurrence; if it keeps happening the fix is fewer Gmail queries per watch (Tier 2: one combined query).
- 2026-10-28 (14th) Nonexistent Microsoft placeholder tool name called again at the 13Z WATCH (7:2x AM ET); rejected, redone with mcp__Microsoft_365__outlook_email_search. No data lost. Per recurrence rule, patches are forbidden; Tier 2/3 fix (write exact tool names into the trigger prompts) still awaits Jorge's yes (asked in the 7:18 AM ET morning email).
- 2026-10-29 (15th) Nonexistent Microsoft placeholder tool name called again at the 01Z WATCH (9:1x PM ET Wed 10-28); rejected, redone with mcp__Microsoft_365__outlook_email_search. No data lost. Per recurrence rule, patches are forbidden; the Tier 2/3 fix (write exact tool names into the trigger prompts) still awaits Jorge's yes (asked in the 7:18 AM ET 10-28 morning email).
- 2026-10-30 PC _UPTIME-HEARTBEAT.md stale again at the 00Z self-test (last update 20:17Z 10-29, about 4 h), same evening pattern as 10-28/29 (stale 20:16Z, back by 06:16Z). PC SYNC-01 mail kept arriving. Second occurrence: likely the PC task sleeps or stops at night. Tier 2/3 fix needs the desktop (decide whether the heartbeat should run overnight); logged in the morning digest, no extra email.
- 2026-10-31 (cloud): RI follow-up on 2026-10-30 line. The PC _UPTIME-HEARTBEAT.md task was SILENT from 10-29 20:17Z to 10-31 16:15Z (about 44 h) and then resumed by itself at 12:15 PM ET. The PC itself was NOT asleep: the file says it has been on since 10-23 11:31 PM with no sleep event ever. So the recurring cause is the heartbeat scheduled task stopping, not the PC sleeping. Third stop in a week; Tier 2/3 fix (replace the task with an enforcer that restarts it) belongs on the desktop.
- 2026-11-09T08:2xZ (cloud, RECURRENCE of the hourly :15 PC memory dip): the RAM guard has gone AMBER near :15 past every hour since 11-08 and RED at 18:15Z 11-08, 03:15Z and 08:15Z 11-09 (2.85 GB free, llama-server 4.2 GB; at 03:15Z a PowerShell process also grew 1.33 to 2.72 GB). Each RED was pushed or logged and recovered within the hour, so it is a chronic condition, not a one-off. Patches are forbidden by Rule 4. Three options for Jorge and RAMBO, each with its failure mode and lifespan: (1) REMOVE the cause: stop the scheduled task that loads the local AI engine at :15, or move it to 3 AM only (Tier 2, permanent; failure mode: lose daytime local-model jobs, which are low value); (2) ENFORCE: cap the engine to 3 GB and schedule a 2-minute check that unloads it when free RAM is under 5 GB (Tier 3, lasts weeks; failure mode: jobs fail mid-run); (3) SUPPRESS: raise the red line lower (Tier 1, days; failure mode: the guard stops protecting the PC). Recommend option 1. WORK-QUEUE item 39 first finds which task owns it. Nothing changes without Jorge's yes.
- 2026-11-10 (16th) (cloud): the nonexistent Microsoft placeholder tool name was called again at the 07:16Z WATCH (the Outlook search); rejected at once and redone with mcp__Microsoft_365__outlook_email_search, no data lost. Recurrence rule: patches forbidden; the Tier 2/3 fix (write the exact tool names into the WATCH and RUNNER trigger prompts) still awaits Jorge's yes.
- 2026-11-10T17:17Z (cloud): RECURRENCE (second time) of the RAM guard heartbeat task CU-RAM-Heartbeat going silent while the PC stays awake: last write 17:08:30Z, noticed stale (8.6 min) at the 17:16Z WATCH; first time was 11-09 19:07Z to 20:10Z (63 min, resumed by itself). Rule 4: patches forbidden. Options: (1) REMOVE the cause: find why the task stops (WORK-QUEUE item 40 is the look-only step) and replace it with a self-restarting task; (2) ENFORCE: a second watchdog task on the PC that restarts CU-RAM-Heartbeat when its file is over 3 min old; (3) SUPPRESS: widen the cloud's stale limit (days, hides the problem). Recommend 2 after item 40 reports. Nothing changes without Jorge's yes.
- 2026-11-10 (cloud): THIRD silent stop of CU-RAM-Heartbeat in 26 h (11-09 19:07Z, 11-10 17:08Z, 11-10 21:04Z), each with the PC awake. Only the second one was pushed; this one is being rechecked. The pattern is tightening, so Rule 4 option 2 (a watchdog task that restarts CU-RAM-Heartbeat when its file is over 3 min old) now looks urgent for the desktop; still needs Jorge's yes and item 40's look-only result first.
2026-11-11T13:42Z - 2026-11-11 · RAM-guard task silent 13:10:28Z to 13:39:31Z (29 min) with the PC awake; healed by itself. 3rd gap in about 14 h (also 22:04Z to 22:48Z 11-10 and 12:11Z to 12:40Z 11-11). Same cause as the earlier entries; the recommended Tier 2/3 fix (watchdog that restarts the task, after WORK-QUEUE item 40) still waits on Jorge.
2026-11-11T14:20Z - 2026-11-11 · 17th recurrence: called the nonexistent tool mcp__Microsoft_Office_365_placeholder_removed for the second page of the Outlook search; the harness rejected it and I redid the page with mcp__Microsoft_365__outlook_email_search. No harm. Same pattern as the earlier 16 entries; the real tool name is mcp__Microsoft_365__outlook_email_search (use offset for page 2).
2026-11-11T16:42Z - 2026-11-11 · RAM-guard task silent again from 16:14:24Z (27+ min at 16:41Z) with the PC awake. 4th gap in about 18 h (22:04Z to 22:48Z 11-10, 12:11Z to 12:40Z, 13:10Z to 13:39Z, 14:35Z to 15:17Z, now 16:14Z onward). Rule 4: this is the same logged issue; the three options and the Tier 2/3 recommendation (watchdog that restarts the task, WORK-QUEUE item 40) are already in the earlier entries and still wait on Jorge's yes.
- 2026-11-11 19:41Z RAM-guard recurrence: another gap 19:10:58Z to 19:37:24Z (26 min), healed on its own; 5th gap in about 21 h. Same unresolved issue; watchdog proposal (WORK-QUEUE item 40, Tier 3) still waits on Jorge yes.
- 2026-11-11 20:41Z RAM-guard recurrence: stale since 20:04:23Z (37 min at 20:41Z), PC alive; pushed once; 6th gap in about 22 h. Watchdog (WORK-QUEUE item 40, Tier 3) waits on Jorge yes.
- 2026-11-11 22:17Z RAM-guard: the 20:04:23Z outage ended at 22:11:08Z (2h07m, healed on its own); 6th gap in about 23 h, longest yet. Same unresolved issue; watchdog (WORK-QUEUE item 40) waits on Jorge yes.
- 2026-11-11 22:47Z RAM-guard recurrence: stale again from 22:11:08Z (36 min at 22:47Z), PC alive; pushed once; 7th gap in about 23 h. Watchdog (WORK-QUEUE item 40, Tier 3) waits on Jorge yes.
- 2026-11-11 23:41Z RAM-guard: the 22:11:08Z outage ended 23:41:21Z (90 min, healed on its own); 7th gap in about 24 h. Same unresolved issue; watchdog (WORK-QUEUE item 40) waits on Jorge yes.
- 2026-11-12 02:17Z wrong-tool-name slip, 18th recurrence: I called a nonexistent Microsoft placeholder tool in the Outlook step of the 02:16Z watch; the harness rejected it and I redid the step with the real tool (mcp__Microsoft_365__outlook_email_search). No data lost. Same pattern as RI entries 11-11 14:20Z; slip is mine, not the harness.
- 2026-11-12 18:17Z - 2026-11-13 04:17Z Outlook search outage (first logged): the Outlook mail search returned 502 or timed out on every watch from 18:17Z to 00:16Z (about 8 h), worked once at 02:16Z (whole gap covered, no job mail), then timed out again at 03:16Z and 04:16Z. Cloud side keeps the mail-check time at the last good value so no window is skipped; Jorge told once by Gmail. Not fixable from here (Microsoft connector). If it repeats, option to remove the single point: forward TeamUsaSales mail to Gmail.
- 2026-11-12 18:07Z usage-limit failures on desktop-executor routines (recurrence of the 10-15 usage-limit issue): "Rambo" 19:34Z and "RAMBO stall watchdog" 18:07Z and 00:07Z failed USAGE_LIMIT_REACHED (default model out). Jorge emailed once; moving them to a cheaper model needs his standing yes.
- 2026-11-13T17:17Z RECURRENCE (RAM guard heartbeat stale while PC awake): _RAM-GUARD-HEARTBEAT.md last wrote 17:01:12Z (12:01 PM Miami), 15 min quiet at 2026-11-13T17:17Z, while _UPTIME-HEARTBEAT.md was fresh (17:12Z). Same family as the seven stale gaps on 11-11. Jorge alerted once (Gmail 1a1d5e9c3c99ede1 + push). Tier 3 watchdog (WORK-QUEUE item 40) still awaits his yes.
- 2026-11-13T17:42Z RAM guard heartbeat quiet from 17:01Z, back by 17:40Z (at least 15 min); recorded under the 17:17Z line above.
- 2026-11-13T19:18Z RAM guard RED again 19:16Z (llama-server 5.1 GB), third time today (12:18Z, 18:17Z, 19:16Z); not re-alerted; the same local model every time. Tier 3 watchdog or removing the local model both await Jorge's yes.
- 2026-11-13T19:42Z RAM guard quiet again from 19:16Z (RED at last write), 26 min at 19:42Z; second quiet spell today; same trigger each time is the local model llama-server near 5 GB. Option A (switch off its auto-start) offered to Jorge.
- 2026-11-13T20:16Z RAM guard RED 2.86 GB at 19:54Z then quiet at least 22 min (third RED/quiet spell today); same llama-server cause; option A awaits Jorge.
- 2026-11-14 (20:17Z): RAM guard heartbeat silent about 61 min (last write 19:15:18Z) while PC uptime fresh (20:13Z); a 0-byte _RAM-GUARD-HEARTBEAT.md.tmp left on Drive at 19:43:55Z (stuck atomic write). Recurrence of the RAM guard quiet/RED issue; Option A (Tier 2, switch off llama-server auto-start) re-offered, awaiting Jorge's yes. Jorge told once (Gmail 1a1dbb4c38cb6e1b + push).
- 2026-11-14T21:17Z: RAM guard quiet spell ended; heartbeat wrote again at 20:58:16Z (about 18 min old at 21:16Z, PC uptime fresh 21:13:02Z). Quiet spell ran about 19:15Z to 20:58Z (about 1 h 43 min). Same recurring issue; Option A still awaits Jorge.
- 2026-11-15 (03:17Z): RAM guard heartbeat silent again about 90 min (last write 01:47:09Z) while PC uptime fresh (03:13:36Z). Second quiet spell in 24 h after the 19:15Z to 20:58Z one. Same recurring issue; Option A (Tier 2) re-offered, awaiting Jorge's yes. Jorge told once for this spell (Gmail 1a1dd35c5246b3f8 + push).
- 2026-11-15T04:17Z: RAM guard quiet spell ended; heartbeat wrote again at 04:16:09Z (spell about 01:47Z to 04:16Z, about 2 h 29 min; PC uptime fresh throughout). Same recurring issue; Option A still awaits Jorge.
- 2026-11-15 (21:42Z): RAM guard heartbeat silent about 75 min (last write 20:27:18Z) while PC uptime fresh (21:41:00Z). Sixth quiet spell since 11-13. Same recurring issue (local llama-server). Option A (Tier 2, switch off auto-start) re-offered, awaiting Jorge's yes. Jorge told once for this spell (Gmail 1a1e1290c2c8143c + push).
- 2026-11-15T22:17Z: RAM guard quiet spell ended; heartbeat wrote again at 22:07:27Z (spell about 20:27Z to 22:07Z, about 1 h 40 min; PC uptime fresh throughout). That write is RED (2.13 GB free, pause flag set). CORRECTION: the top-8 process list this time shows NO llama-server; the biggest are msedge 1.3 GB, claude 1.0 GB and 'Grok Bot' 0.8 GB. So the earlier 'same llama-server cause' is UNVERIFIED for this spell; Option A may not be enough on its own. Three options: A (Tier 2, switch off llama-server auto-start), B (Tier 3 memory watchdog, WORK-QUEUE item 40), C (Tier 2, remove or limit the Grok Bot / extra browser load). Awaiting Jorge. Not re-alerted (already told once this spell).
- 2026-11-15T23:17Z: RAM guard wrote RED at 22:07:27Z then silent again: last write about 69 min old at 23:16Z, PC uptime fresh (23:14:12Z). Pattern worth noting: both quiet spells followed a RED write or a low-memory stretch, so the guard may be getting starved itself when RAM is low. Same recurring issue; not re-alerted (Jorge already told 21:42Z, Gmail 1a1e1290c2c8143c). Tier 2 or 3 options stay open: A (switch off llama-server auto-start), B (Tier 3 memory watchdog), C (find and trim the real memory hog first: read-only top-memory list). Awaiting Jorge.
- 2026-11-15T23:42Z: RAM guard wrote again 23:25:06Z (spell 22:07Z to 23:25Z, about 78 min), RED again (3.74 GB free, pause flag set). Top processes again show no llama-server (claude, msedge, chrome, pwsh, MsMpEng, ChatGPT, Grok Bot earlier): it looks like general memory pressure from many open apps, so the llama-server explanation is now doubtful. Option C (read-only top-memory list, then decide) is the honest next step before any fix.
- 2026-11-16T03:17Z: llama-server (2.4 GB) is back in the RAM guard top list at 22:10 Miami with new process tesseract; the Outbox BLOCKER (gemma3:4b timeout) names low free memory as the cause. So memory pressure is the root, llama-server is one contributor on some spells and not others. Option C (read-only top-memory list) still the honest next step.
- 2026-11-16 (05:17Z): RAM guard quiet again: last write 04:17:45Z (GREEN), about 59 min old at 05:16Z while PC uptime not re-read; Jorge already told for this recurring issue (Gmail 1a1e1290c2c8143c at 21:42Z 11-15); not re-alerted; Options A/B/C still await Jorge.
- 2026-11-16 (06:17Z): RAM guard quiet again: last write 04:17:45Z (GREEN), about 2 h old at 06:17Z while PC uptime fresh (06:14:40Z). Same recurring issue; Jorge already told; not re-alerted; Options A/B/C still await Jorge.
- 2026-11-16T07:17Z: RAM guard quiet spell ended; heartbeat wrote again at 07:18:13Z (GREEN, 10.43 GB free, pause flag off). Spell about 04:17Z to 07:18Z, about 3 h; PC uptime fresh throughout. Same recurring issue; Options A/B/C still await Jorge.
- 2026-11-16T17:17Z: RAM guard AMBER (new kind of event, not a quiet spell): 12:14:44 ET (17:14:44Z) free RAM 5.37 GB, pause flag set (new work paused until 6 GB is back). Biggest: Memory Compression 1061MB, Dropbox 768MB (new in the list), ChatGPT 630MB, claude 626MB. No llama-server in the list again, consistent with the corrected cause in this file. Logged only; AMBER only pauses new work and clears itself at 6 GB; will re-read next hour and alert Jorge only if it goes RED (below 4 GB) or stays AMBER for hours. Options A/B/C still await Jorge.
- 2026-11-16T18:18Z: RAM guard quiet again: last write 17:15:00Z (AMBER 5.37 GB, pause flag set), about 62 min old at 18:17Z while PC uptime fresh (18:16:06Z). Same recurring issue; Jorge already told; not re-alerted; Options A/B/C still await Jorge. Whether AMBER cleared is unknown until the next write.
- 2026-11-16T19:18Z: RAM guard quiet again: last write 17:15:00Z (AMBER), about 2 h old at 19:16Z while PC uptime fresh (19:16:18Z). Same recurring issue; Jorge already told; not re-alerted; Options A/B/C still await Jorge.
- 2026-11-16T19:42Z: RAM guard RED (first RED seen live this session): written 14:34:36 ET (19:34:36Z), free RAM 1.64 GB, pause flag True, AI processes set below-normal priority. Biggest: updater 767MB (new in the list), claude 663+598MB, Grok Bot 590MB, msedgewebview2 590MB, Dropbox 508MB, MsMpEng 505MB, ChatGPT 480MB. No llama-server again (cause correction stands). Jorge told once: Gmail 1a1e5e1acb8be873 plus push. Options A/B/C still await Jorge; offered a work-queue item 'list what is using the memory and propose a permanent fix' (needs his yes).
- 2026-11-16T21:18Z: RAM guard quiet again: last write 19:36:57Z (RED 1.64 GB), about 1 h 40 min old at 21:17Z while PC uptime fresh (21:10:50Z). Same recurring issue; Jorge already told; not re-alerted; Options A/B/C still await Jorge.
- 2026-11-16T23:18Z: RAM guard quiet again: last write 19:36:57Z (RED 1.64 GB), about 3 h 40 min old at 23:17Z while PC uptime fresh (23:13:30Z). Same recurring issue; Jorge already told; not re-alerted; recovery unconfirmed; Options A/B/C still await Jorge.
- 2026-11-16T23:42Z: RAM guard quiet spell ENDED: wrote again 18:20:05 ET (23:20:05Z), AMBER 4.16 GB free (was RED 1.64 GB at 19:34Z), pause flag still True. Spell 19:37Z to 23:20Z, about 3 h 43 min; PC uptime fresh throughout. Biggest: Grok Bot 664MB, claude 657MB, msedgewebview2 605MB, ChatGPT 544MB, Dropbox 533MB; no updater, no llama-server. Same recurring issue; Options A/B/C still await Jorge; the Dropbox process (new in the lists since 17:15Z) is worth a look in the memory list.
- 2026-11-17T00:18Z: RAM guard wrote 19:11:06 ET (00:11:06Z): RED 3.98 GB free (the line is 4 GB), pause flag set; the guard bounced AMBER 4.16 GB at 23:20Z to RED 3.98 GB at 00:11Z, so memory sits right at the line. New process name identity_helper (likely Edge, unverified). Same recurring issue; Jorge already told; not re-alerted; Options A/B/C still await Jorge.
- 2026-11-17T02:19Z: RAM guard wrote again 21:16:02 ET (02:16:02Z): AMBER 4.45 GB free, pause flag set. llama-server=5320MB is BACK in the top list (the local model is loaded), plus Memory Compression 913MB, claude 658MB, Dropbox 556MB, chrome 514MB. So the cause is mixed: when the local model runs it takes about 5.3 GB and pushes the PC to the amber/red line; at other times (14:34 ET RED, 19:11 ET RED) llama-server was NOT in the list and browsers, Claude, ChatGPT, Grok Bot, Dropbox and Defender did it. Same recurring issue; Options A/B/C still await Jorge; Jorge already told (Gmail 1a1e5e1acb8be873); not re-alerted.
- 2026-11-17T02:42Z: RAM guard back to GREEN: wrote 21:40:56 ET (02:40:56Z), 6.32 GB free, pause flag OFF, new work resumes. llama-server dropped to 1024MB; Memory Compression 2485MB. The squeeze episode ran about 14:34 ET (RED) to 21:40 ET (GREEN) with AMBER/RED swings at the line. Options A/B/C still await Jorge.
- 2026-11-17T04:42Z: RAM guard wrote AMBER 4.74 GB at 23:40:56 ET (04:40:56Z), llama-server 2740MB, Memory Compression 1738MB, pause flag set. The local model keeps loading and unloading (5.3 GB at 02:16Z, 1.0 GB at 02:40Z, 0.5 GB at 03:41Z, 2.7 GB at 04:40Z): that is the swing between AMBER and GREEN. Same recurring issue; Options A/B/C await Jorge; not re-alerted.
- 2026-11-17T07:42Z: RAM guard AMBER 4.74 GB at 02:40:58 ET (llama-server 983MB, Memory Compression 989MB, pause flag set). Pattern worth noting: the dips to AMBER keep landing on the :40 and :15 readings (21:16, 23:40, 00:15, 02:40 ET), so something starts hourly near those minutes (the hourly Grok/Claude routines or the local model); a read-only top-memory list at :40 would show which. Options A/B/C still await Jorge; not re-alerted.
- 2026-11-17 09:41Z (04:41 ET): RAM guard AMBER 4.81 GB again at the :40 mark (Memory Compression 3.1 GB, llama-server 0.8 GB, browsers). Same recurring pattern; Options A/B/C still await Jorge. Not RED, no new alert.
- 2026-11-17 13:41Z (08:41 ET): RAM guard AMBER 5.76 GB at the :40 mark (Edge, Claude, ChatGPT; llama-server not in top list this time). Same recurring :15/:40 dip pattern; Options A/B/C still await Jorge. Not RED, no new alert.
- 2026-11-17 14:41Z (09:41 ET): RAM guard RED 3.18 GB at the :40 mark; llama-server 2.8 GB (the local model) was the cause this time. Guard paused new work and lowered AI priority on its own. Fourth RED since 11-16 in the same pattern; Options A/B/C (remove or cap the local model, enforce a memory ceiling, add RAM) still await Jorge. Not emailed again (already told 11-16); alert only if still RED at the 15:16Z watch.
- 2026-11-17 15:40Z (10:40 ET): RAM guard heartbeat file trashed by Drive sync again (second time since 11-16 15:26Z). A .tmp copy appears while the swap happens, so the guard keeps writing. Next WATCH finds the file by title and records the new id.
- 2026-11-17 16:41Z (11:41 ET): RAM at the :40 mark about 4.6 GB free (RAM meter 86 percent used, claude 0.7 GB, ChatGPT 0.7 GB, chrome, Dropbox, Defender). AMBER scale. Guard heartbeat file synced late (33 min old) while other PC files synced fine: another Drive sync gap. Options A/B/C still await Jorge. No new alert.
- 2026-11-17 17:14Z (12:14 ET): RAM guard RED 3.09 GB (msedge 0.9 GB, ChatGPT 0.8 GB, claude 0.75 GB; pause flag set). Fifth RED since 11-16, now also at :14 not only :40; browsers and chat apps, not only llama-server. Options A/B/C (cap local model, enforce memory ceiling, add RAM) still await Jorge. Not re-emailed.
- 2026-11-17 18:41Z (13:41 ET): RAM guard RED 3.04 GB with llama-server 4.7 GB (the local model) at the :40 mark; earlier today's RED at 12:14 and 12:36 ET was browsers and chat apps. Sixth RED since 11-16. Mixed cause confirmed. Jorge alerted once 17:42Z; Option A (cap the local model) is the recommendation and awaits his yes.
- 2026-11-17 19:40Z (14:40 ET): RAM guard RED 3.2 GB; llama-server 4.0 GB plus Grok Bot 1.0 GB at the :40 mark (second llama-server RED today: 13:41 ET 4.7 GB, 14:40 ET 4.0 GB). Option A (cap the local model) still awaits Jorge's yes. Not re-emailed.
- 2026-11-17 20:40Z (15:40 ET): RAM guard AMBER 4.18 GB; llama-server 5.1 GB at the :40 mark again (13:41 ET 4.7 GB, 14:40 ET 4.0 GB, 15:40 ET 5.1 GB). The local model spikes every hour at :40. Option A (cap the local model) awaits Jorge's yes; no new alert.
- 2026-11-17 21:40Z (16:40 ET): RAM guard AMBER 4.14 GB; llama-server 3.9 GB at the :40 mark (fourth in a row: 4.7, 4.0, 5.1, 3.9 GB). Option A (cap the local model) awaits Jorge's yes; no new alert.
- 2026-11-17 22:40Z (17:40 ET): RAM guard RED 3.14 GB at the :40 mark; this time llama-server only 1.7 GB, so browsers, chat apps and Grok Bot (1.1 GB) also count. Eighth RED/AMBER at :40 in a row today. Option A (cap the local model) awaits Jorge's yes. Also: guard security watch flagged new process names MbamBgNativeMsg, git, TwainClientU; likely Malwarebytes Browser Guard, a git process and a scanner client; not confirmed.
- 2026-11-18 01:41Z (20:41 ET Tue): RAM at the :40 mark about 4.1 GB free (RAM meter 87 percent used; Memory Compression 0.9 GB, claude 0.65 GB, Grok Bot 0.6 GB, ChatGPT 0.5 GB, chrome). AMBER scale, no alert. Guard file synced late again (32 min old) while the meter and uptime synced fine. Options A/B/C still await Jorge.
- 2026-11-18 03:19Z: RAM guard RED 2.03 GB at 21:43 ET (lowest today); new process names vmmem, vmwp, cowork-svc, ConfigServiceAgent, SDXHelper, csc point to the Claude Cowork VM starting, which takes several GB. Guard stale spells (91 min) are Drive sync gaps; the guard itself keeps writing. Option A (cap the local model) is not enough alone; Cowork VM memory cap is also needed. Awaits Jorge.
- 2026-11-18 06:19Z: RAM guard file silent 02:43Z to 06:16Z (3 h 33 min) then resumed GREEN 10.15 GB; third sync-gap of this kind in 24 h, longest 3h43. Guard itself keeps running. Awaits Jorge on RAM cap.
- 2026-11-18 22:19Z: RAM guard RED 3.26 GB at 17:09 ET (Photos and notepad newly started); guard paused new work itself. Same pattern as 11-17. Cap-the-memory question still awaits Jorge.
- 2026-11-18 23:19Z: RAM guard RED again, 2.25 GB at 17:33 ET (ChatGPT 812 MB, Grok Bot 622 MB top); second RED this evening, 3.26 GB at 17:09 ET. Pattern holds: ordinary app load, no single culprit. Cap-the-memory question still awaits Jorge; nothing else to apply without his yes.
- 2026-11-19 02:19Z: RAM guard silent 3 h 42 min while PC uptime fresh; alerted Jorge once (email 1a1f19777841f50d plus push). Third long silence in about 36 h; longest gap before 3 h 43. If it resumes with a normal reading, it was Drive sync again (RI pattern: sync gap, not a dead guard); if not, desktop must restart CU-RAM-Heartbeat (RED ask).
- 2026-11-19 04:19Z: RAM guard resumed after a 5 h 36 min silence (22:34Z to 04:10Z), the longest sync gap so far; the 02:19Z alert (threshold 'past 3 h 42 min') proved a false alarm. LESSON for the alert rule: with a fresh uptime file, wait for 6 h before alarming; a guard that is truly dead would also stop its RED pause flags, so the stale file alone is weak evidence. Option to propose to Jorge (Rule 4, Tier 3): have the desktop write the guard file to a local path plus mirror, or have the uptime script also report the guard's last-run time, so the cloud can tell sync lag from a dead guard.
- 2026-11-22 04:19Z: RAM guard silent 20:51:25Z (11-21) to 03:53:33Z (about 7 h 2 min) while PC uptime stayed fresh; alerted once at 03:18Z (past the 6 h rule). It resumed AMBER 5.31 GB free, pause flag True. NEW: its 'new process names' line now lists about 100 names (baseline list apparently reset) and a stray _RAM-GUARD-HEARTBEAT.md.tmp (0 bytes, 04:00:30Z) appeared again. Recurrence count: sync-gap silences now 5 or more in 5 days. Rule 4 applies: no more patches. Tier 3 option (guard also writes last-run time into the uptime file) is still unapproved; Tier 2 option (stop writing the guard to Drive, mirror locally and report by email) also awaits Jorge. Desktop WORK-QUEUE item 41 still open.
- 2026-11-23: RAM guard silent again (sixth time in 6 days): main file last written 18:41Z, back at 23:14Z (4 h 33 min), its .tmp copy stopped at 21:41Z as a 0-byte file, and the PC uptime file also paused from 21:58Z until about 23:11Z (about 1 h 13 min). No alarm sent (under the 6 h rule). Rule 4 still applies: Tier 2 (remove the guard's file-swap write that leaves .tmp files) or Tier 3 (scheduled restart check) waits on Jorge. Cloud EXEC-01.
- 2026-11-24 (EXEC-01 cloud): RAM guard main file went quiet again. Gaps seen today: 00:16Z to 02:13Z, 03:28Z to 04:26Z, 06:42Z to 10:08Z (3 h 26 min). PC uptime file stayed fresh throughout (Drive sync gap, not a dead PC); level stayed RED (about 1.1 to 1.6 GB free, Chrome). No alarm sent (under the 6 h rule). Seventh day in a row. Tier 2 or Tier 3 fix still awaits Jorge (see 2026-11-23 line and WORK-QUEUE item 41).
- 2026-11-24 16:17Z (EXEC-01 cloud): 6-hour RAM guard silence alarm sent (push plus Gmail), outage 10:08Z to at least 16:17Z. Same-day gaps: 00:16Z-02:13Z, 03:28Z-04:26Z, 06:42Z-10:08Z, 10:08Z onward. Tier 2 or Tier 3 fix still awaits Jorge's yes to see three options.
- 2026-11-24 19:00Z (EXEC-01 cloud): RAM guard returned after the 10:08Z to 19:00Z gap (8 h 52 min, one 6 h alarm sent 16:17Z). Level still RED. Tier 2 or Tier 3 fix still awaits Jorge's yes to see three options.
- 2026-11-25 (cloud, 13:42Z): RAM guard heartbeat file replaced in Drive (old id 1KmR... trashed 13:29:03Z, new id 1_AwD... created 13:29:38Z). Possible cause of part of the silent spells. Recurrence of RI RAM guard silence; Tier 2/3 options still await Jorge's yes. #RAMGuard
- 2026-11-25 (cloud, 21:17Z): RAM guard heartbeat file replaced a second time today (id 1Gaksl5a_uM-c-7TyLm49Z0K4cEd9eTdt, created 21:08:44Z); stored as a generic file type so its text cannot be previewed. Strengthens the delete-and-recreate theory for part of the silent spells. Tier 2/3 options still await Jorge's yes. #RAMGuard
- 2026-11-27T18:17Z RAM guard heartbeat silent again: last write 17:37:38Z (written only once after the 16:23Z to 17:37Z spell), 39 min quiet at 18:16Z while PC uptime fresh (18:16Z). Same recurring issue (see 11-11 to 11-15 entries; local llama-server pressure; RAMBO says RAM 92 percent at 17:08Z with duplicate watcher scripts). Not re-pushed (already pushed once today at 16:41Z). Option A (Tier 2, switch off llama-server auto-start) and Tier 3 watchdog (WORK-QUEUE item 40) still await Jorge's yes. Rule 4: no patches proposed.
- 2026-12-24T07:2xZ (cloud, RECURRENCE — stuck RAMBO PowerShell window pile-up): PC helper found ~99 hung 'RAMBO' PowerShell windows (new one every 3-10 min since 12-23 5:22 PM ET, free RAM 1.4 GB of 32), killed all 99 at ~1:30 AM ET; leaking watcher task NOT identified (suspects: VTES-RAMBO-WATCHDOG, VTES-RAMBO-AUTOHEAL_V1, CU-Rambo-Health, CU-Rambo-StuckDetector, VTES-GOOSE-EXECUTOR-WATCH, CU-Inbox-Job-Watcher). Same family as 12-23 beige windows and 35+ stray PowerShell. Rule 4: patches forbidden. Options sent to Jorge by Gmail: (1) Tier 2 find and delete the leaking task (recommended); (2) Tier 3 sweep every 10 min closing RAMBO windows older than 15 min; (3) Tier 1 manual closing. Awaits Jorge's yes. Proof: EXECUTED_FOR-JOEY-ONLY_GOOSE-NOT-ANSWERING_2026-12-23.md #RAMBO

- 2026-12-21 (control panel, split lineage; family of the 2026-10-06 panel entries): Cloud could see only the online panel (v68) and the newest PC file, so it told Jorge his "page 86" was probably a misread 68, and built a permit document list without knowing PC panel page 83.0 already listed 101 documents. Two panels with two counters and no shared copy on Drive. Per Rule 4 the durable fix is Tier 2 (one panel, the other retired) once Jorge picks which; not a patch.

- 2026-12-21 (nightly self-copy loop, first logged): in Drive folder id 1XwRqmCXo5l9AacHPlMQn6fS8dD9OsZue the 14598 plan revision PDF has been re-copied about once a day from 2026-12-13 to 2026-12-21, each copy adding another "TUS-26-1041_" prefix to the name (up to 9 seen). Seen by search only; the job doing it was not identified and nothing was moved or deleted. Fix needs the desktop filing script located.
- 2026-12-24T11:2xZ (cloud, weekly check): PR #14 base claude/chaude-code-max20-kp2o46 had conflicts in AGENTS.md, CLAUDE.md, GEMINI.md, RECURRING-ISSUES.md (all additive on both sides). Resolved by keeping both sides, no text removed. Incoming CLAUDE.md notary section is headed '## 14' and sits after '## 22' (numbering oddity left as written; Jorge's text not edited). #TRK-2026-9017

- 2026-12-31T00:17Z (cloud, RECURRENCE of "PC Claude lane capped, Codex fallback cannot act", logged 2026-10-09 through 2026-10-15; new symptom): on 2026-12-30 (ET afternoon) four test orders (rollback test, and the RAMBO, COWORK and GOOSE proof-of-concept replies) went to the Codex fallback and each came back BLOCKED because Codex "could not read the required startup manifest" (a fifth, RAMBO-REPAIR, was declined on the word "credential"). No executor was tested and nothing changed. Patches forbidden (recurrence 7+). Options: (1) Tier 2, remove the cause: the watcher never fails over to Codex for orders that need Drive or the PC, so they wait for the Claude lane (lifespan: permanent); (2) Tier 3, enforcement: the hourly cloud watch re-sends any EXECUTED_CODEX that says BLOCKED once the Claude lane is open (lifespan: as long as the watch runs); (3) remove the Codex failover entirely (permanent, loses text-only overflow). Recommended: 1. Needs Jorge's yes before any PC change. #EXEC-01 #TRK-2026-9017

- 2027-01-01T21:17Z (cloud, RECURRENCE of RI-015 "scheduled automation silently dead while the scheduler says success"): PC helper RAMBO's OCR 4-lane status report found the Lane-1 OCR worker stalled about 6 days (no new worker log line since 2026-12-26; RAM governor sees no worker process; Task Scheduler reports success every few minutes). Backlog last measured late December. Same signature as RI-015 (four OCR tasks disabled 2026-08-15) and RI-002 (process alive, output not growing). Rule 4 options, for Jorge: (1) Tier 2 REMOVE: retire the scheduled wrapper and replace Lane 1 with one supervised worker that exits loudly if its output file stops growing; lifespan long, cost: a rebuild. (2) Tier 3 ENFORCE: keep it, add a growth check on the worker log that alerts after 3 quiet cycles and restarts it; lifespan weeks, cost: small. (3) Tier 1 SUPPRESS (charter-disfavoured): just restart the task by hand; lifespan days. Recommend option 2 now, option 1 if it stalls again. Needs Jorge's yes before any PC change. #RI-015 #RI-002 #EXEC-01
