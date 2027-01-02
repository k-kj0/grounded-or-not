"""Grounded or not: check an AI answer against a policy, using simple word rules."""
import json
import re
import sys

STOP = set("a an the is are was be been to of in on for with and or but we you your our "
           "i it this that can will may if at by from as get offer do does "
           "has have had there here".split())
NEGATIONS = {"not", "no", "never", "without", "cannot"}
ABSOLUTES = {"all", "every", "any", "always", "anytime", "guaranteed"}
LIMITS = {"only", "unless", "except"}


def words(text):
    text = text.lower().replace("can't", "cannot").replace("won't", "will not")
    text = text.replace("n't", " not")
    return re.findall(r"[a-z]+|\d+", text)


def stem(word):
    for ending in ("ing", "ed", "s"):
        if word.endswith(ending) and len(word) - len(ending) >= 3:
            return word[:-len(ending)]
    return word


def keywords(text):
    skip = STOP | NEGATIONS | ABSOLUTES | LIMITS
    return {stem(w) for w in words(text) if w not in skip and not w.isdigit()}


def missing_condition(claim, source):
    """True if the policy says 'with/if/after/before X' and the claim leaves X out."""
    found = re.search(r"\b(?:with|if|after|before)\b(.+)", source.lower())
    return bool(found) and not keywords(found.group(1)) <= keywords(claim)


def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?;])\s+|\n+", text) if s.strip()]


def split_claims(answer):
    claims = []
    for sentence in split_sentences(answer):
        parts = re.split(r",\s*(?:and|but)\s+|\s+but\s+", sentence)
        claims += [p.strip(" .!?;") for p in parts if p.strip(" .!?;")]
    return claims


def judge(claim, sources):
    claim_keys = keywords(claim)

    def score(source):
        return len(claim_keys & keywords(source)) / len(claim_keys) if claim_keys else 0

    best = max(sources, key=score, default="")
    match = score(best)
    if match < 0.4:
        return "NOT SUPPORTED", "", "The policy box says nothing about this claim."

    said, known = set(words(claim)), set(words(best))
    extra_numbers = {w for w in said if w.isdigit()} - known
    if extra_numbers and any(w.isdigit() for w in known):
        return "CONTRADICTED", best, "The numbers do not match the policy."
    if bool(said & NEGATIONS) != bool(known & NEGATIONS):
        return "CONTRADICTED", best, "One says yes and the other says no."
    if extra_numbers:
        return "NOT SUPPORTED", best, "The policy does not give this number."
    if (said & ABSOLUTES) - known:
        return "NOT SUPPORTED", best, "The answer promises more than the policy does."
    if (known & LIMITS) - said or missing_condition(claim, best):
        return "NOT SUPPORTED", best, "The answer drops a condition from the policy."
    if match < 0.7:
        return "NOT SUPPORTED", best, "Only part of this appears in the policy."
    return "SUPPORTED", best, "The words, numbers and yes/no agree."


def check(reference, answer):
    sources = split_sentences(reference)
    results = []
    for claim in split_claims(answer):
        verdict, evidence, reason = judge(claim, sources)
        results.append({"claim": claim, "verdict": verdict,
                        "evidence": evidence, "reason": reason})
    return results


def show(reference, answer):
    print(f"\nAnswer: {answer}")
    for r in check(reference, answer):
        print(f"  [{r['verdict']}] {r['claim']}")
        print(f"      {r['reason']} {r['evidence']}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--demo"]:
        with open("examples.json", encoding="utf-8") as f:
            data = json.load(f)
        for case in data["cases"]:
            show(data["policy"], case["answer"])
    elif len(sys.argv) == 3:
        show(sys.argv[1], sys.argv[2])
    else:
        print('Use: python checker.py --demo  OR  python checker.py "policy" "answer"')
