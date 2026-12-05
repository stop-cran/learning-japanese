"""Focused checks for the two observed 麻 option-set failures."""
import itertools
import unittest

import n1lib
import reading_exposure as exposure
import reading_options as ro


class CurationRegression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards, _ = n1lib.load_cards()
        cls.pool = [exposure.PCard(c, fm) for c, (fm, _) in cls.cards.items()]
        cls.by_id = {c.kanji: c for c in cls.pool}

    def test_curated_meaning_options_can_coexist(self):
        target = self.cards["麻"][0]
        for a, b in itertools.combinations(["麻", *target["distractors"]], 2):
            conflict = (
                b in self.cards[a][0].get("quiz_exclusions", [])
                or a in self.cards[b][0].get("quiz_exclusions", [])
            )
            self.assertFalse(conflict, f"{a}/{b} cannot coexist as curated meaning options")

    def test_starter_plus_one_holder_cannot_offer_attested_o(self):
        target = self.by_id["麻"]
        starter = [c for c in self.pool if "starter" in c.tags]
        pool = exposure.starter_pool(starter, target) + [self.by_id["汚"]]
        result = exposure.reach(target, "on", ro.key("マ"), pool, ro.excluded_keys(target))
        self.assertNotIn("お", result["reachable"],
                         "The old 麻 reading お must not be a wrong answer in this supported padded pool")


if __name__ == "__main__":
    unittest.main()
