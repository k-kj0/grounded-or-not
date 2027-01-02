# Grounded or not

Checks which claims in a support bot's answer are backed by a policy. Python 3 only.

Run these inside the `grounded-or-not` folder:

- Demo: `python checker.py --demo`
- Tests: `python -m unittest`
- Web page: `python local_server.py`, then open http://localhost:8000

Live page: https://grounded-or-not-alpha.vercel.app

## Where it gets it wrong
It matches words, not meaning, so "money back within a month" is not matched to "refunds within 30 days".

## What I would change
Add a meaning-based model and compare it with these rules on more examples.

## Help used
Claude wrote the first version of the code and page. (Add what Codex did and what you changed.)
