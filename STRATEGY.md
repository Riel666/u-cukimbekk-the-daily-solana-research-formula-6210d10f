# Strategy — "Seven O'Clock Scan"

Judge criteria, in order: (1) practical AI workflow for daily Solana research and alerting as ordered steps, (2) data sources, models and tools named, (3) daily loop in order, (4) alert design, (5) real-world behaviour.

- Ordered steps from the first words: a fixed 07:00 UTC run, pull, score, flag, alert, log, review — a desk could run it tomorrow.
- Named sources and tools: Helius and Birdeye for data, Telegram for routing — no guesswork about where each piece comes from.
- Alert design with suppression: score threshold 7/10, dedupe 24h, cap 5 a day, so the desk is not spammed.
- Real-world behaviour: retry 3x with backoff, then a loud 'data stale' alert and signals stopped — it fails safe and loud, not silently.
- Self-correcting: a weekly review kills any rule under a 30% hit rate, so the formula improves instead of rotting.
