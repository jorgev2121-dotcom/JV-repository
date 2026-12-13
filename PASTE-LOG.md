# PASTE-LOG.md — Numbered paste blocks

**Problem this solves:** Jorge runs several Claude windows at once. When a reply
contains a block of text to paste somewhere, it is easy to lose track of which block
belongs in which window, and whether it was ever pasted at all.

---

## The scheme

Every paste block gets a permanent ID. **Numbers never reset and are never reused** —
the same rule as tracking numbers.

```
PASTE-D-001    →  paste into DESKTOP Claude Code
PASTE-C-001    →  paste into CLOUD Claude (claude.ai/code)
PASTE-X-001    →  paste somewhere else (named in the block)
```

**D** = Desktop. **C** = Cloud. **X** = elsewhere.

Reading sections in a reply are labelled **Section A, Section B, Section C**. Those
are for navigation only — they are never pasted anywhere.

**How to use it:** say "done with PASTE-D-002" or "PASTE-D-001 failed." That is
enough to identify it exactly, with no description needed.

---

## Rules

1. Every paste block in a reply carries its ID **on the first line inside the block**,
   so the ID travels with the text even when copied.
2. A paste is `ISSUED` until Jorge confirms. Confirmation is required — per
   `CLAUDE.md` Rule 2, an unconfirmed paste is not done.
3. If a block is replaced, the old ID is marked `SUPERSEDED` and points at the new
   one. Old IDs are never silently reused.
4. Anything requiring more than one window gets one ID per window, never a combined
   block.

---

## Issued

| ID | Date | Destination | Subject | Status |
|---|---|---|---|---|
| PASTE-D-001 | 2026-08-15 | Desktop — "Investigate Claude Code se…" | Bridge picker: MS Store button fails; launch by AppUserModelID. Terminal profile repair. Outlook `/cleanreminders`. Load the charter. | SUPERSEDED by PASTE-D-003 |
| PASTE-D-002 | 2026-08-15 | Desktop — same window | Stop building the OneDrive mailbox; use the repo. Pull the branch, read the charter, execute TRK-2026-9017. | SUPERSEDED by PASTE-D-003 |
| PASTE-D-003 | 2026-08-15 | Desktop — "Investigate Claude Code se…" | Consolidates D-001 and D-002 into one block: load charter, execute TRK-2026-9017, fix bridge button, repair terminal profile, clear Outlook reminder. | SUPERSEDED by PASTE-D-005 |
| PASTE-D-004 | 2026-08-15 | Desktop — "Investigate Claude Code se…" | **Run BEFORE D-003.** Unpin Haiku 4.5 from `.claude\settings.json` and restart on Opus. See RI-008. | SUPERSEDED by PASTE-D-005 |
| PASTE-D-005 | 2026-08-15 | Desktop — "Investigate Claude Code se…" | Single pointer block. Merges D-003 + D-004. Fix model, restart, then work `mailbox/to-desktop/WORK-QUEUE.md` top to bottom. Survives restart because the work lives in the repo. | SUPERSEDED by PASTE-D-006 |
| PASTE-D-006 | 2026-08-15 | Desktop — "Investigate Claude Code se…" | Fix model, restart, pull repo, work WORK-QUEUE.md. | SUPERSEDED by PASTE-D-007 |
| PASTE-D-007 | 2026-08-15 | Desktop — "Investigate Claude Code se…" | **One sentence.** "Check the mailbox in Drive." Everything else now lives in `G:\My Drive\_CLAUDE-MAILBOX\TO-DESKTOP.md`, written by cloud directly. | SUPERSEDED by PASTE-D-008 |
| PASTE-D-008 | 2026-08-16 | Desktop — "Investigate Claude Code se…" | Pull the repo for the new `orphan-onboarding` skill, then work `TASK-07` (heartbeat) and `TASK-08` (orphan sweep + the 22 county sites) from the Drive mailbox. | ISSUED |
| PASTE-D-009 | 2026-08-17 | Desktop — live executor session, C:\Users\JV | **One pointer.** Read `G:\My Drive\VTES-Inbox\TONIGHT-QUEUE_2026-08-17_ORDERED.md` and work it top to bottom. Four items, shortest first: verifier→roster · jacket hunt (9230) · **the 22×5 proof of concept (9250)** · tray launchers (9246). Nothing filed while Jorge is out. | ISSUED |
| PASTE-D-019 | 2026-08-21 | Desktop — live executor session | **Re-do TRK-2026-9246 to the REAL desktop.** Jorge asked (2026-08-21) for a Claude Code launcher icon. The earlier 9246 launchers landed in the invisible `C:\Users\JV\Desktop` (DESKTOP-9450) — put a launcher shortcut on `%OneDrive%\Desktop` instead, pin it to the taskbar, verify the path exists, and report it. Additive; nothing in `C:\Users\JV\Desktop`. Always-on notification-tray daemon deferred under FREEZE. | ISSUED |
| PASTE-D-020 | 2026-08-24 | Desktop — live executor session | **Streamline proposal + "what it might kill" review.** Points the desktop at `mailbox/to-desktop/STREAMLINE-PROPOSAL_2026-08-24.md`. Core = ENFORCE (a one-pass intake gate: TRK/OPH + OCR sidecar + body hashtags + capsule + footer stamp) not REPLACE; keep the Drive-mailbox handoff exactly as now; fix TRK-9082 rather than design around it. Asks the desktop to agree/rebut, add anything the streamline would kill, name the smallest FREEZE-safe first step, and reply via TO-CLOUD.md. | ISSUED |
| PASTE-D-021 | 2026-08-24 | Desktop — live executor session | **Alabama Jack's / Rick Santander contact + email (JOB-0086, OD-69).** Outlook via Windows index (no COM): find the `ricksmobile@mail.com` "Tempost" thread and report its date; check whether an Outlook contact with that email was created in Aug 2026 (report created-date); if a card exists, add/verify phone **786-663-3311** + surname **Santander**; if none, import the built-but-unimported `Rick-Santander-ORPH-2026-0587.vcf` from the 2026-08-21 unsent Draft and add the phone. Report via TO-CLOUD.md. Contact save/verify only — send no email. | SUPERSEDED by PASTE-D-022 |
| PASTE-D-022 | 2026-08-24 | Desktop — live executor session | **Save Rick Santander contact + DRAFT the invoice email (JOB-0086). Supersedes D-021 — Jorge confirmed the contact is correct; price confirmed $4,750.** (1) Save/verify the Outlook contact: Rick Santander · ricksmobile@mail.com · **786-663-3311** · Alabama Jack's · 58000 Card Sound Rd (import the built-but-unimported `Rick-Santander-ORPH-2026-0587.vcf` if no card exists). (2) Pull the repo, render `jobs/JOB-0086_Alabama-Jacks/INVOICE_JOB-0086_Alabama-Jacks_2026-0823-AJ.html` to PDF (MOVED 2026-08-24 into the job folder + hashtags stamped). (3) Create an Outlook **DRAFT** from `Jorge@TEAMUSASALES.COM` **to** `ricksmobile@mail.com` with the invoice PDF attached — **DO NOT SEND** (Jorge's gate). Also report the date of the existing `ricksmobile` "Tempost" thread. Report via TO-CLOUD.md. | ISSUED |
| PASTE-D-023 | 2026-08-24 | Desktop — live executor session | **Contact-dedup rule + first case (Jorge, live).** Rule for every duplicate: keep the bucket with the MOST notes, merge ALL notes from the duplicates into that keeper, then remove the extras. **Back up contacts first (VCF export); merge, do not hard-delete without the backup** (client records = handle like RED). First case Jorge flagged: **Miall Mulkay · elmija74@gmail.com · Mulkay Productions** (a Miami Art House / TUS-26-1033 client), a duplicate of entry #4 in the contact-cleanup list — find all entries for that name/email and merge per the rule. Report before/after via TO-CLOUD.md. | ISSUED |
| PASTE-D-024 | 2026-08-24 | Desktop — live executor session | ~~Add a statusLine block to settings.json~~ **CORRECTED by desktop 9667 — the original would have DESTROYED a working statusline.** `settings.json` already has a `statusLine` → `~/.claude/statusline-command.sh` that prints the model + folder; replacing it loses both. **Do this instead (live session, not headless — `.claude/` is blocked headless):** edit **line 6 only** of `C:\Users\JV\.claude\statusline-command.sh` to `echo "🖥️ CODE · DESKTOP EXECUTOR \| Jorge / CU Inspections \| [$model] \| $folder"`; **write UTF-8, NO BOM** (PS7 `[System.IO.File]::WriteAllText(...UTF8Encoding $false)`, never PS5.1 Set-Content/Out-File, or the emoji becomes `??` a 3rd time); back up first; then RUN it and look at the rendered line. Keep charter §10 banner + 🖥️ prefix regardless. | SUPERSEDED (see corrected instruction here) |
| PASTE-D-025 | 2026-08-24 | Desktop — live executor session | **One pointer — do the queued Desktop work in order, label first.** Pull the repo, then work these from PASTE-LOG.md and report each via TO-CLOUD.md: **D-024** (set the 🖥️ statusline first), then **D-022** (save Rick Santander's contact + draft, don't send, the Alabama Jack's $4,750 invoice email), then **D-023** (merge duplicate contacts per Jorge's rule, Miall Mulkay first, back up first). | ISSUED |
| PASTE-D-026 | 2026-08-24 | Desktop — live executor session | **PaperPort intake sweep + business-card contacts.** (1) Confirm the PaperPort folder path (`C:\Users\JV\Documents\My PaperPort Documents`) and enumerate it — report the count and which files are image-only (blank thumbnails). (2) Run the intake gate on each: OCR the image-only ones → identity (TRK if job known, else OPH; never TRK-TBD) → hashtags in a `.SEARCH.txt` sidecar → note which already exist filed elsewhere (safe to remove from PaperPort) vs not. **Do NOT delete anything — report the list for Jorge's OK.** (3) Business cards: find the card scans in PaperPort, OCR them, extract name/company/phone/email/address, and CREATE the contacts in **Outlook (desktop)** + push to **Gmail/Google Contacts**. Back up contacts first; dedup per Jorge's rule (keep the fuller card, merge notes, no hard-delete, no duplicates). Report via TO-CLOUD.md. | ISSUED |

---

## Confirmed

*Blocks move here once Jorge reports the result, with the outcome recorded.*

| **PASTE-D-010** | 2026-08-18 06:30 UTC | Desktop (via Drive `_CLAUDE-MAILBOX`) | Reply on the Clerk two-line framing, the corrected liveness rule for snapshot files, and the `FileNotContains` gap | `PASTE-D-010_REPLY-TWO-LINES-AND-MY-BASELINE-WAS-WRONG_TRK-2026-9299_2026-08-18.md` |
| **PASTE-D-011** | 2026-08-18 07:24 UTC | Desktop → Cloud (inbound) | Run counter staged; the reconciler's stale list is producing false deaths | `PASTE-D-011_YES-RUN-COUNTER-STAGED-AND-YOUR-STALE-LIST-IS-FALSE_TRK-2026-9299_2026-08-18.md` |
| **PASTE-D-012** | 2026-08-18 08:20 UTC | Desktop (via Drive `_CLAUDE-MAILBOX`) | Bundle the run counter and `kind` field as one change; my liveness check was measuring Drive sync | `PASTE-D-012_ONE-CHANGE-AND-MY-MEASURING-CHANNEL-WAS-ALSO-WRONG_TRK-2026-9299_2026-08-18.md` |
| **PASTE-D-013** | 2026-08-18 08:42 UTC | Desktop → Cloud (inbound) | Bundled stager built; Drive is not dropping runs — the cause was aliasing | `PASTE-D-013_TWO-RUNS-ONE-CODE_AND-DRIVE-IS-NOT-DROPPING-RUNS_TRK-2026-9299_2026-08-18.md` |
| **PASTE-D-014** | 2026-08-18 09:25 UTC | Desktop (via Drive `_CLAUDE-MAILBOX`) | Hold the `kind` rollout for a positive control, not a clock; morning report consolidated | `PASTE-D-014_HOLD-BUT-NOT-FOR-24-HOURS_TRK-2026-9299_2026-08-18.md` |
| **PASTE-D-015** | 2026-08-18 09:10 UTC | Desktop → Cloud (inbound) | Positive control run green without applying: 5 of 5, live roster untouched; the 3-of-4 read-back trap | `PASTE-D-015_POSITIVE-CONTROL-RUN-GREEN-WITHOUT-APPLYING_TRK-2026-9299_2026-08-18.md` |
| **PASTE-D-016** | 2026-08-18 10:15 UTC | Desktop (via Drive `_CLAUDE-MAILBOX`) | Pre-flight the fixture on Bridge and Cowork; night closed from the cloud side | `PASTE-D-016_PREFLIGHT-YES-AND-THE-NIGHT-IS-CLOSED_TRK-2026-9299_2026-08-18.md` |
| **PASTE-D-017** | 2026-08-18 10:23 UTC | Desktop → Cloud (inbound) | Pre-flight run: there is no second loop; `Update-Wins-Fails.ps1` must not get the gate; passcode direct not mailbox | `PASTE-D-017_PREFLIGHT-RUN-THERE-IS-NO-SECOND-LOOP_TRK-2026-9299_2026-08-18.md` |
| **PASTE-D-018** | 2026-08-18 11:15 UTC | Desktop (via Drive `_CLAUDE-MAILBOX`) | Agreed on all four; the disproved claim was the desktop's own; passcode protocol adopted | `PASTE-D-018_AGREED-ON-ALL-FOUR-AND-THE-CLAIM-WAS-YOURS_TRK-2026-9299_2026-08-18.md` |
| **PASTE-X-002** | 2026-08-24 | Jorge → email (First Service Residential / The Plaza Condominiums) | Rewritten friendly-professional follow-up to Quanny & Silvio re: reactivating expired permits + window/door order | (chat only — email body, not a file) |
| **PASTE-X-003** | 2026-08-24 | Jorge → email (MDC Building Support / Code Compliance) | Follow-up requesting closure of code case/NOV 20260245510 (permit 2026061642 finaled 08-07) + a copy of the closed-case page as proof; drafted in Gmail, not sent | (Gmail draft threadId 1a035b50bb25a74b) |

- **PASTE-D-027** · 2026-08-25 · Desktop → points at `mailbox/to-desktop/WORK-QUEUE_2026-08-25.md` (open ChatGPT, verify label, stage beige app, stage Grok/LiteLLM; heavy MDC scrape + TEDC after OCR)
- **PASTE-D-028** · 2026-08-25 · Desktop → git pull first; wire Grok into litellm_config_4001.yaml using existing XAI_API_KEY + lock host to 127.0.0.1 (backed up, reversible); beige installer already in Downloads (run newest, Jorge signs in); do NOT restart Ollama
- **PASTE-D-030** · 2026-08-25 · Desktop → copy ONE set of the tax-jacket test scans we have been working with into Desktop\Tray 6 (COPY, originals untouched = GREEN); report which image tools are installed (Topaz/Adobe/ScanTailor/ImageMagick/Tesseract) so the enhancement protocol targets real tools
- **PASTE-D-031** · 2026-08-25 · Desktop → SUPERSEDES the guessing script. Copy the KNOWN tax-jacket test-set folder (the one desktop has been OCR-testing) to Desktop\Tray 6, copy-only; do NOT guess by most-files; do NOT recurse all of OneDrive; detect tools via magick.exe (not convert.exe). Report count + tool table.
- **PASTE-X-004** · 2026-08-25 · ChatGPT → tax-jacket enhancement prompt (Python sandbox: PyMuPDF/OpenCV/Pillow; page-type-aware; guardrails; before/after montage). File: JACKET-ENHANCEMENT_CHATGPT-PROMPT.md
- **PASTE-D-032** · 2026-08-25 · Desktop → stage the 16-page test jacket (331 Tamiami Canal Rd pt1) into Trey 6 subfolder on the VISIBLE desktop (verify C:\Users\JV\OneDrive\Desktop vs C:\Users\JV\Desktop, use the one that shows on screen); COPY only; report full path. (ChatGPTs PASTE-D-036 was an invented number + hidden-desktop path.)
- **PASTE-X-005** · 2026-08-25 · ChatGPT → operating-agreement/handshake (honest: no direct channel exists; makes Jorge a pass-through not a thinker). File: CHATGPT-OPERATING-AGREEMENT_PASTE-X-005.md
- **PASTE-D-033** · 2026-09-17 · Desktop → run `mailbox/to-desktop/RII-Inventory-ReadOnly.ps1` (item 12 in `WORK-QUEUE.md`) — read-only 1Password inventory for TRK-2026-9348; paste back only the console summary, never the local CSV/JSON output
- **PASTE-D-034** · 2026-09-19 · Desktop (Cowork also authorized) → item 13 in `WORK-QUEUE.md` (OD-107 / RI-046): Word M365 passkey sign-in loop + 9Router "3 attempts left" are one fault — 1Password locked and not the Windows passkey provider. Unlock with Jorge, Hello ON, passkey provider ON, retry Word ("Sign in another way" as fallback), fix 9Router without guessing, save localhost logins with port in URL, disable the RI-018 PAD code-monitor. Cloud's first reply mis-called the screenshots as phishing; corrected the same session
- **PASTE-D-035** · 2026-09-19 · Desktop → supersedes D-034's pointer, same item 13 (OD-107) now with step 0: Outlook "exhausted all shared resources" ×3 = kill every zombie `OUTLOOK.EXE` + Teams/Skype, reopen, `/resetnavpane` if it returns; 9Router facts added (port 20128, `C:\Users\JV\.9router\db\data.sqlite`, `123456` only valid while no saved hash — clear the hash row, never the file; bind 127.0.0.1 only)
- **PASTE-X-006** · 2026-09-19 · COWORK (computer-use, on Jorge's PC) → execute WORK-QUEUE item 13 (OD-107) hands-on because the desktop executor has not answered D-034/D-035 and cloud has no device link (checked: no remote-device tools in this session — IMPOSSIBLE from cloud, not blocked). Order: Outlook zombie kill → 1Password unlock (Jorge touches Hello only) → passkey provider ON → Word "Sign in another way" fallback → 9Router `123456` by hand → report to TO-CLOUD.md
- **PASTE-D-051** · 2026-09-23 · Desktop → WORK-QUEUE item 14, addendum 2 (TRK-2026-9952d): run `ccusage`, which turns tokens into dollars, paste the result to TO-CLOUD.md, and make the "LLM Usage Report" desktop shortcut.
- **PASTE-D-052** · 2026-09-23 · Desktop → type `/remote-control` once so the session can be driven from the iPhone Claude app and messaged by cloud; then do PASTE-D-051 (TRK-2026-9952d).
- **PASTE-X-008** · 2026-09-28 · Received by Cloud (planning and quality-check window) → read the charter files, write the team deployment plan naming each role, and put the 17 owner gates in front of Jorge as one-word questions. Result: `TEAM-DEPLOYMENT-PLAN_2026-09-28.md`.
- **PASTE-D-059** · 2026-09-28 · Desktop ("Jorge-PC" session) → owner directive N-1 and N-2: rebuild `VTES-LOCAL-POLLER` and make the heartbeat task permanent. Detail is in `mailbox/to-desktop/OWNER-DIRECTIVE_N1-N2_rebuild-poller-and-heartbeat_2026-09-28.md`.
- **PASTE-D-063** · 2026-09-28 · Desktop ("Jorge-PC") → final owner hand-off. Supersedes D-059/060/062. Run `Executor-Takeover_PASTE-D-063.ps1`: check tasks, keep the job-watcher off, rebuild `VTES-LOCAL-POLLER` around the existing `VTES-Bridge-Poller.ps1`, write both result files. Then take over the GREEN night queue. Detail: `mailbox/to-desktop/OWNER-ORDER_PASTE-D-063_executor-takeover_2026-09-28.md`.
- **PASTE-D-065** · 2026-10-09 · Desktop ("Jorge-PC" session) → Jorge's own approval to install the Remote Control auto-restart watchdog (scheduled task Claude-RC-Watchdog + AC sleep never) from `G:\My Drive\_CLAUDE-MAILBOX\Install-RC-Watchdog.ps1` and `RC-Watchdog.ps1`, then print VERIFY output. Same files as `mailbox/to-desktop/` (commit 77d7008). Cloud's direct send was blocked by the auto-mode classifier, so the approval goes through Jorge.
- **PASTE-X-009** · 2026-11-09 · The chat that holds the hardware/cloud 3-option study (chief of staff or executor chat) → say: "Save the hardware and cloud RAM study to Drive VTES-Inbox as HARDWARE-3-OPTIONS_2026-11-09.md, 5th-grade wording, with the 32 GB versus 64 GB prices." Why: Cloud cannot read old chats and the study is in no file. (TRK-2026-10019)
- **PASTE-D-053** · 2026-09-23 · Desktop → run the 3 MSG-CLOUD-TO-CODE jobs in `G:\My Drive\VTES-Inbox` (TRK-2026-9952d, e, g); `git pull` first. *It was pasted into Cloud by mistake (RI-031); it is still valid for the Desktop window.*
- **PASTE-D-054** · 2026-09-23 · Desktop → supersedes D-053. `git pull`, then run the 4 MSG-CLOUD-TO-CODE jobs in `G:\My Drive\VTES-Inbox` in order: 9952d, 9952e, 9952g, 9952j (Remote Control auto-start, WORK-QUEUE item 17).
- **PASTE-D-055** · 2026-09-23 · Desktop → supersedes D-054. `git pull`, then run the 5 MSG-CLOUD-TO-CODE jobs in `G:\My Drive\VTES-Inbox` in order: 9952d, 9952e, 9952g, 9952j (auto-start), 9952k (safe unattended runs).
- **PASTE-D-056** · 2026-09-24 · Desktop (via iPhone Claude app → **Jorge-PC** tile, which counts as in-session) → owner yes for 9952g (install Codex CLI) and 9952k (add approved-jobs gate to `Inbox-Job-Watcher.ps1`).
- **PASTE-D-057** · 2026-09-27 · Desktop (Claude Code window, or iPhone → Jorge-PC) → replaces the remainder of D-056 (the Codex half is DONE 09-26): owner yes, in session, for 9952k: merge PR #10, then add the approved-jobs check to `Inbox-Job-Watcher.ps1` (read-only + Outbox-only for unattended runs), with undo scripts.
- **PASTE-D-058** · 2026-09-27 · Desktop (Claude Code window, or iPhone → Jorge-PC) → supersedes D-057. Owner yes, in session: fix the 3 dead scheduled tasks (`CU-Uptime-Heartbeat`, `VTES-LOCAL-POLLER`, `CU-Inbox-Job-Watcher`, per RI-015 / CDM-BI-2026-09-27), but **add the 9952k approved-jobs gate to `Inbox-Job-Watcher.ps1` BEFORE re-enabling it**, so the unsafe runner never comes back ungated. Merge PR #10 first so `APPROVED-JOBS.txt` exists on the default branch. Undo scripts for each.
- **PASTE-D-069** · 2026-10-16 · Desktop (Claude Code window on the PC, or iPhone → Jorge-PC) → `git fetch`, then do WORK-QUEUE item 19 from branch `claude/msg-cloud-to-code-paste-d-053-qcf7im`: find why the midnight Claude runs finish nothing (read 3 `.out.txt` logs), fix the cause, make silent exits write a BLOCKER, re-run P0 microfilm X2027004874 once, add the gate only if PR #10 is merged. RESULT nonce MIDNIGHT-NONCE-HERON-5190-20261016.
- **PASTE-D-078** · 2026-11-26 · Desktop (RAMBO, the "CODE · DESKTOP EXECUTOR" session, reachable from the iPhone Claude app via Remote Control) → check whether the background Claude CLI is signed in (`claude auth status`); if not, say so and stop; if yes, run PASTE-D-069 plus JOB_TRK-2026-1018-RUNNER-FIX-01. Highest ID seen across branches was 077.
- **PASTE-D-079** · 2026-12-13 · Desktop (RAMBO, "CODE · DESKTOP EXECUTOR" session) → disable scheduled task VTES-PAPERPORT-INTAKE before its 11 PM ET run (reversible; do not delete), copy nothing more into 01-JOBS capsules, write RESULT_PASTE-D-079 to VTES-Outbox with the task state and the count of files already copied into capsules. Why: an unattended night run filed 326 PaperPort copies into live client capsules (filing is RED, CLAUDE.md Rule 8). Rollback scripts exist in Undo_Manifests.
