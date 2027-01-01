from unittest import TestCase

from rouge.rouge_score import Ngrams, rouge_n


class NgramOverlapTest(TestCase):
    def test_repeated_matches_keep_left_order(self):
        left = Ngrams(["b", "a", "b", "b", "c"], exclusive=False)
        right = Ngrams(["a", "b", "b", "d"], exclusive=False)
        for _ in range(2):
            result = left.intersection(right)
            self.assertEqual(result._ngrams, ["b", "a", "b"])
            self.assertFalse(result.exclusive)
        self.assertEqual(left._ngrams, ["b", "a", "b", "b", "c"])
        self.assertEqual(right._ngrams, ["a", "b", "b", "d"])

    def test_bigram_multiplicity_is_clipped(self):
        # The first sequence contains three "a b" and two "b a".
        # Only two "a b" and one "b a" can match.
        score = rouge_n(["a b a b a b"], ["a b a b"], n=2,
                        exclusive=False, raw_results=True)
        self.assertEqual(score, {"hyp": 5, "ref": 3, "overlap": 3})
