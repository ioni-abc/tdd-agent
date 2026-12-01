import unittest


import unittest

class AgentTest_get_page(unittest.TestCase):

    def test_get_page_1(self):
        page_util = PageUtil([1, 2, 3, 4], 1)
        self.assertEqual(page_util.get_page(1), [1])

    def test_get_page_2(self):
        page_util = PageUtil([1, 2, 3, 4], 1)
        self.assertEqual(page_util.get_page(2), [2])

    def test_get_page_3(self):
        page_util = PageUtil([1, 2, 3, 4, 5], 2)
        self.assertEqual(page_util.get_page(1), [1, 2])
        self.assertEqual(page_util.get_page(2), [3, 4])
        self.assertEqual(page_util.get_page(3), [5])

    def test_get_page_4(self):
        page_util = PageUtil([1, 2, 3, 4], 2)
        self.assertEqual(page_util.get_page(2), [3, 4])

    def test_get_page_5(self):
        data = ["a", "b", "c", "d", "e", "f", "g"]
        page_util = PageUtil(data, 3)
        pages = [page_util.get_page(n) for n in range(1, page_util.total_pages + 1)]
        combined = []
        for page in pages:
            combined.extend(page)
        self.assertEqual(combined, data)

import unittest

class AgentTest_get_page_info(unittest.TestCase):

    def test_get_page_info_1(self):
        page_util = PageUtil([1, 2, 3, 4], 1)
        self.assertEqual(
            page_util.get_page_info(1),
            {
                "current_page": 1,
                "per_page": 1,
                "total_pages": 4,
                "total_items": 4,
                "has_previous": False,
                "has_next": True,
                "data": [1],
            },
        )

    def test_get_page_info_2(self):
        page_util = PageUtil([1, 2, 3, 4], 1)
        info = page_util.get_page_info(2)
        self.assertEqual(info["current_page"], 2)
        self.assertEqual(info["has_previous"], True)
        self.assertEqual(info["has_next"], True)
        self.assertEqual(info["data"], [2])

    def test_get_page_info_3(self):
        page_util = PageUtil([1, 2, 3, 4], 1)
        info = page_util.get_page_info(4)
        self.assertEqual(info["current_page"], 4)
        self.assertEqual(info["has_previous"], True)
        self.assertEqual(info["has_next"], False)
        self.assertEqual(info["data"], [4])

    def test_get_page_info_4(self):
        page_util = PageUtil([1, 2, 3, 4, 5], 2)
        info = page_util.get_page_info(3)
        self.assertEqual(info["current_page"], 3)
        self.assertEqual(info["per_page"], 2)
        self.assertEqual(info["total_pages"], 3)
        self.assertEqual(info["total_items"], 5)
        self.assertEqual(info["has_previous"], True)
        self.assertEqual(info["has_next"], False)
        self.assertEqual(info["data"], [5])

    def test_get_page_info_5(self):
        page_util = PageUtil(["a", "b", "c"], 10)
        info = page_util.get_page_info(1)
        self.assertEqual(info["current_page"], 1)
        self.assertEqual(info["per_page"], 10)
        self.assertEqual(info["total_pages"], 1)
        self.assertEqual(info["total_items"], 3)
        self.assertEqual(info["has_previous"], False)
        self.assertEqual(info["has_next"], False)
        self.assertEqual(info["data"], ["a", "b", "c"])

import unittest

class AgentTest_search(unittest.TestCase):

    def test_search_1(self):
        page_util = PageUtil([1, 2, 3, 4], 1)
        self.assertEqual(
            page_util.search("1"),
            {
                "keyword": "1",
                "total_results": 1,
                "total_pages": 1,
                "results": [1],
            },
        )

    def test_search_2(self):
        data = ["apple", "banana", "grape", "pineapple"]
        page_util = PageUtil(data, 10)
        info = page_util.search("apple")
        self.assertEqual(info["keyword"], "apple")
        self.assertEqual(info["total_results"], 2)
        self.assertEqual(info["results"], ["apple", "pineapple"])

    def test_search_3(self):
        page_util = PageUtil(["apple", "banana", "grape"], 2)
        info = page_util.search("zzz")
        self.assertEqual(info["keyword"], "zzz")
        self.assertEqual(info["total_results"], 0)
        self.assertEqual(info["results"], [])

    def test_search_4(self):
        data = ["a1", "a2", "a3", "b1"]
        page_util = PageUtil(data, 2)
        info = page_util.search("a")
        self.assertEqual(info["keyword"], "a")
        self.assertEqual(info["total_results"], 3)
        self.assertEqual(info["total_pages"], 2)
        self.assertEqual(info["results"], ["a1", "a2", "a3"])

    def test_search_5(self):
        page_util = PageUtil([10, 21, 33, 5], 4)
        info = page_util.search("2")
        self.assertEqual(info["keyword"], "2")
        self.assertEqual(info["total_results"], 1)
        self.assertEqual(info["results"], [21])