# PRE-MORTEM 2026-12-25 (EXEC-01 cloud) #TRK-2026-9017 #EXEC-01
What could fail today, and the guard:
1. Context compaction (ctx ~520k of 1M, threshold 784k): all state is in repo logs; resume from last-mail-check and SELFTEST-LOG.
2. Holiday: Jorge may be offline. Open yes/no questions stay open; no notification counts as consent. Nothing outward is sent.
3. Codex/PC lane capped (Goose key capped repeat): relayed once already; log only. PC headless daily cap resets on the new calendar day.
4. Governor: allowed seven_day; if status turns warning, drop helper agents.
5. Push failure: retry with backoff; no work lives only in conversation.
6. Held security/finance notices (LastPass account change, Amazon order receipt): stay held with details left out until Jorge answers.
