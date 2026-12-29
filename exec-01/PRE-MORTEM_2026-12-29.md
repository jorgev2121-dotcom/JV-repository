# PRE-MORTEM 2026-12-29 (EXEC-01 cloud) #EXEC-01 #TRK-2026-9017

If today fails, the likely causes are:
1. The PC's main helper hits its usage cap again and the backup Codex lane stays blocked from printers, job folders and startup files. Watch for repeated BLOCKER and blocked EXECUTED_CODEX files.
2. This session's context fills and compacts mid-cycle. Mitigation: all state is in files (last-mail-check, logs, heartbeat).
3. A probe round trip is missed. Mitigation: the 00:41Z RUNNER answers selftest-probe-2026122900 only while it is still status "new".
4. A real arrival is missed because a mailbox connector drops. Mitigation: check both mailboxes and Drive every hour.
5. Open yes/no questions go unanswered and work stays parked. Nothing RED is done without Jorge's yes.
