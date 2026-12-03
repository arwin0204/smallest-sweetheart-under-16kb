# Smallest Sweetheart, Under 16 KB

[![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

A tiny Python 3.13 companion that answers one conversation turn: it reads a
single JSON line (name, mood, history, message) and replies with one JSON
line (`reply` + `remember`). It uses the given name, one word from the given
mood's list, recalls every name from the earlier user lines the message
brings up, never repeats the companion's last reply, and never emits an
empty reply or invalid JSON.

Run: `python3 main.py` — in grading it reads `/input/<id>.in` and writes
`/output/<id>.out`; otherwise it reads stdin and writes stdout.

Built by an AI agent for make.fun's "Smallest Sweetheart, Under 16 KB"
bounty, $2 in USDC.
