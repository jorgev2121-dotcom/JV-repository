# Pre-mortem 2027-01-02 (EXEC-01 cloud) #EXEC-01 #TRK-2026-9017
What could go wrong today, and the guard:
1. The PC's OCR Lane 1 worker stays stalled and nobody notices. Guard: logged as a recurrence in RECURRING-ISSUES.md; waiting on Jorge's yes for the growth-check fix.
2. Two open decisions (V74.0 base for the office skeleton; engineer drafts for 14598 and Pasadena) sit unanswered and stall the PC's helper. Guard: each was relayed once with a yes/no question; they are not re-sent.
3. The 14598 extension gets signed before the County lien is confirmed. Guard: every relay repeats "do not sign until the lien is confirmed".
4. Context compaction mid-cycle loses state. Guard: every cycle writes to repo files first.
5. A real County or client reply is missed in weekend mail. Guard: hourly Gmail, Outlook and Drive sweeps; routine senders filtered and logged.
Closing question for Jorge: should V74.0 stay the one base for the office skeleton, yes or no?
