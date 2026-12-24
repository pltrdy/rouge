from unittest import TestCase

import rouge


class NonExclusiveRougeLTest(TestCase):
    def setUp(self):
        self.rouge = rouge.Rouge(
            metrics=["rouge-l"], exclusive=False, raw_results=True)

    def assert_counts(self, hyp, ref, overlap, hyp_count, ref_count):
        score = self.rouge.get_scores(hyp, ref)[0]["rouge-l"]
        self.assertEqual(
            score, {"hyp": hyp_count, "ref": ref_count, "overlap": overlap})

    def test_repeated_hypothesis_sentence(self):
        self.assert_counts(
            "the cat sat. the cat sat. the cat sat.", "the cat sat.", 3, 9, 3)

    def test_repeated_reference_sentence(self):
        self.assert_counts(
            "the cat sat.", "the cat sat. the cat sat. the cat sat.", 3, 3, 9)

    def test_union_lcs_example_from_paper(self):
        # The union of "w1 w2" and "w1 w3 w5" covers 4 of the 5 words.
        self.assert_counts(
            "w1 w2 w6 w7 w8. w1 w3 w8 w9 w5.", "w1 w2 w3 w4 w5.", 4, 10, 5)

    def test_repeated_words_in_one_sentence(self):
        self.assert_counts("1 2 1 2", "1 2 3 4 5 1 2 6", 4, 4, 8)

    def test_scores_stay_within_bounds(self):
        score = rouge.Rouge(exclusive=False).get_scores(
            "the cat sat. the cat sat. the cat sat.", "the cat sat.")[0]
        self.assertAlmostEqual(score["rouge-l"]["r"], 1.0)
        self.assertAlmostEqual(score["rouge-l"]["p"], 1 / 3.0)
        self.assertAlmostEqual(score["rouge-l"]["f"], 0.5)
