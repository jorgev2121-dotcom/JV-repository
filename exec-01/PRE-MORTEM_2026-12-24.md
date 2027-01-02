# PRE-MORTEM 2026-12-24 (EXEC-01 cloud) #TRK-2026-9017 #EXEC-01
What could fail today, and the guard:
1. Context compaction (ctx ~770k of 1M): all state is in repo logs; resume from last-mail-check and SELFTEST-LOG.
2. Codex/PC lane capped (Goose key capped repeat): relayed once already; log only.
3. Governor: allowed seven_day; if status turns warning, drop helper agents.
4. Push failure: retry with backoff; no work lives only in conversation.
5. Open owner questions unanswered: never treated as consent.
