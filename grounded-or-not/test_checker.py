import json
import unittest

from checker import check

with open("examples.json", encoding="utf-8") as f:
    DATA = json.load(f)


def verdicts(answer):
    return [r["verdict"] for r in check(DATA["policy"], answer)]


class CheckerTests(unittest.TestCase):
    def test_three_examples(self):
        got = [verdicts(c["answer"]) for c in DATA["cases"]]
        self.assertEqual(got, [["SUPPORTED"], ["NOT SUPPORTED"],
                               ["SUPPORTED", "NOT SUPPORTED"]])

    def test_wrong_number(self):
        self.assertEqual(verdicts("Refunds are available within 60 days."), ["CONTRADICTED"])

    def test_flipped_no(self):
        self.assertEqual(verdicts("Shipping fees are refunded."), ["CONTRADICTED"])

    def test_overpromise(self):
        self.assertNotIn("SUPPORTED", verdicts("All purchases are refunded, even without a receipt."))

    def test_missing_condition(self):
        self.assertEqual(verdicts("Refunds are available within 30 days."), ["NOT SUPPORTED"])


if __name__ == "__main__":
    unittest.main()
