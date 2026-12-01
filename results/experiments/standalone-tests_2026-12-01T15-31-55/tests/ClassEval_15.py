import unittest


import unittest

class AgentTest_match_in_pattern(unittest.TestCase):

    def test_match_in_pattern_1(self):
        # Docstring example: the only 'A' in "AB" is at index 0.
        boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        self.assertEqual(boyerMooreSearch.match_in_pattern("A"), 0)

    def test_match_in_pattern_2(self):
        # 'B' occurs once in "AB", at index 1.
        boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        self.assertEqual(boyerMooreSearch.match_in_pattern("B"), 1)

    def test_match_in_pattern_3(self):
        # 'A' occurs at indices 0 and 2 of "ABAB"; the rightmost is 2.
        boyerMooreSearch = BoyerMooreSearch("ABAABA", "ABAB")
        self.assertEqual(boyerMooreSearch.match_in_pattern("A"), 2)

    def test_match_in_pattern_4(self):
        # 'B' occurs at indices 1 and 3 of "ABAB"; the rightmost is 3.
        boyerMooreSearch = BoyerMooreSearch("ABAABA", "ABAB")
        self.assertEqual(boyerMooreSearch.match_in_pattern("B"), 3)

    def test_match_in_pattern_5(self):
        # Every position holds 'A' in "AAAA"; the rightmost is the last index, 3.
        boyerMooreSearch = BoyerMooreSearch("AAAAAA", "AAAA")
        self.assertEqual(boyerMooreSearch.match_in_pattern("A"), 3)

import unittest

class AgentTest_mismatch_in_text(unittest.TestCase):

    def test_mismatch_in_text_1(self):
        # Docstring example: aligned at 0, "ABC" matches "ABA" up to index 2, where 'A' != 'C'.
        boyerMooreSearch = BoyerMooreSearch("ABAABA", "ABC")
        self.assertEqual(boyerMooreSearch.mismatch_in_text(0), 2)

    def test_mismatch_in_text_2(self):
        # "AB" fully matches the text at position 0, so there is no mismatch: -1.
        boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        self.assertEqual(boyerMooreSearch.mismatch_in_text(0), -1)

    def test_mismatch_in_text_3(self):
        # "AB" fully matches the text at position 3 ("AB" at indices 3 and 4): -1.
        boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        self.assertEqual(boyerMooreSearch.mismatch_in_text(3), -1)

    def test_mismatch_in_text_4(self):
        # Aligned at 0, text[0]='X' differs from pattern[0]='A'; the only mismatch is at index 0.
        boyerMooreSearch = BoyerMooreSearch("XBCD", "ABC")
        self.assertEqual(boyerMooreSearch.mismatch_in_text(0), 0)

    def test_mismatch_in_text_5(self):
        # Aligned at 2, "CDX" matches text indices 2 and 3 ('C', 'D') but text[4]='E' differs from 'X'.
        boyerMooreSearch = BoyerMooreSearch("ABCDEF", "CDX")
        self.assertEqual(boyerMooreSearch.mismatch_in_text(2), 4)

import unittest

class AgentTest_bad_character_heuristic(unittest.TestCase):

    def test_bad_character_heuristic_1(self):
        # Docstring example: "AB" occurs in "ABAABA" at positions 0 and 3.
        boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        self.assertEqual(boyerMooreSearch.bad_character_heuristic(), [0, 3])

    def test_bad_character_heuristic_2(self):
        # "XY" never occurs in "ABCDEF", so the list of positions is empty.
        boyerMooreSearch = BoyerMooreSearch("ABCDEF", "XY")
        self.assertEqual(boyerMooreSearch.bad_character_heuristic(), [])

    def test_bad_character_heuristic_3(self):
        # The pattern equals the whole text, so it occurs once, at position 0.
        boyerMooreSearch = BoyerMooreSearch("ABC", "ABC")
        self.assertEqual(boyerMooreSearch.bad_character_heuristic(), [0])

    def test_bad_character_heuristic_4(self):
        # "AA" occurs in "AAAA" at overlapping positions 0, 1 and 2; all must be reported.
        boyerMooreSearch = BoyerMooreSearch("AAAA", "AA")
        self.assertEqual(boyerMooreSearch.bad_character_heuristic(), [0, 1, 2])

    def test_bad_character_heuristic_5(self):
        # "AB" occurs only once, at the end of "XXXXAB", at position 4.
        boyerMooreSearch = BoyerMooreSearch("XXXXAB", "AB")
        self.assertEqual(boyerMooreSearch.bad_character_heuristic(), [4])