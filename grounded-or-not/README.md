# Grounded or not

Checks which claims in an AI answer are supported by a policy. Python 3 only, no installs.

- Demo: `python checker.py --demo`
- Tests: `python -m unittest`
- Web page: `python app.py`, then open http://localhost:8000

## Where it gets it wrong
- "Money back within a month" is marked not supported, because it matches words and not meaning.
- "Refunds are available within 30 days" is marked supported, although it drops "with a receipt".

## What I would change
Detect missing conditions first, then try a meaning-based model.

## Help used
(Write what Codex and Claude each did, and what you changed.)
