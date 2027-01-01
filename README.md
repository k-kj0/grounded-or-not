# Grounded or not

Checks which claims in a support bot's answer are backed by a policy.

Live: https://grounded-or-not-alpha.vercel.app

## Run it (Python 3, no installs)
    cd grounded-or-not
    python checker.py --demo
    python -m unittest
    python local_server.py    # then open http://localhost:8000

## Where it gets it wrong
It matches words, not meaning, so "within a month" does not match "30 days".
It only spots conditions that start with "with", "if", "after" or "before".

## What I would change
Compare meaning, not just words.

## Help used
Claude wrote the first version of the code and page.
