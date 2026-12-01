import unittest


import unittest

import numpy as np

class AgentTest_similarity(unittest.TestCase):

    def test_similarity_1(self):
        # Docstring example: [1, 1] vs [1, 0] -> 0.7071067811865475
        vector_1 = np.array([1, 1])
        vector_2 = np.array([1, 0])
        result = float(VectorUtil.similarity(vector_1, vector_2))
        self.assertAlmostEqual(result, 0.7071067811865475, places=7)

    def test_similarity_2(self):
        # Identical vectors have cosine similarity 1.0
        vector_1 = np.array([1, 2, 3])
        vector_2 = np.array([1, 2, 3])
        result = float(VectorUtil.similarity(vector_1, vector_2))
        self.assertAlmostEqual(result, 1.0, places=7)

    def test_similarity_3(self):
        # Orthogonal vectors have cosine similarity 0.0
        vector_1 = np.array([1, 0])
        vector_2 = np.array([0, 1])
        result = float(VectorUtil.similarity(vector_1, vector_2))
        self.assertAlmostEqual(result, 0.0, places=7)

    def test_similarity_4(self):
        # Vectors pointing in opposite directions have cosine similarity -1.0
        vector_1 = np.array([1, 2, 3])
        vector_2 = np.array([-1, -2, -3])
        result = float(VectorUtil.similarity(vector_1, vector_2))
        self.assertAlmostEqual(result, -1.0, places=7)

    def test_similarity_5(self):
        # Consistent with cosine_similarities docstring: [1, 2, 3] vs [4, 5, 6] -> ~0.97463185
        vector_1 = np.array([1, 2, 3])
        vector_2 = np.array([4, 5, 6])
        result = float(VectorUtil.similarity(vector_1, vector_2))
        self.assertAlmostEqual(result, 0.9746318461970762, places=7)

import numpy as np

import unittest

class AgentTest_cosine_similarities(unittest.TestCase):

    def test_cosine_similarities_1(self):
        # Docstring example: [1, 2, 3] vs [[4, 5, 6], [7, 8, 9]] -> [0.97463185, 0.95941195]
        vector1 = np.array([1, 2, 3])
        vectors_all = [np.array([4, 5, 6]), np.array([7, 8, 9])]
        result = np.asarray(VectorUtil.cosine_similarities(vector1, vectors_all), dtype=float)
        expected = np.array([0.97463185, 0.95941195])
        np.testing.assert_allclose(result, expected, atol=1e-7)

    def test_cosine_similarities_2(self):
        # Output has shape (num_vectors,): one similarity per row in vectors_all
        vector1 = np.array([1, 2, 3])
        vectors_all = [np.array([4, 5, 6]), np.array([7, 8, 9]), np.array([1, 0, 0])]
        result = np.asarray(VectorUtil.cosine_similarities(vector1, vectors_all))
        self.assertEqual(result.shape, (3,))

    def test_cosine_similarities_3(self):
        # Identical row gives 1.0, orthogonal row gives 0.0, parallel row gives 1.0
        vector_1 = np.array([1, 0])
        vectors_all = [np.array([1, 0]), np.array([0, 1]), np.array([2, 0])]
        result = np.asarray(VectorUtil.cosine_similarities(vector_1, vectors_all), dtype=float)
        expected = np.array([1.0, 0.0, 1.0])
        np.testing.assert_allclose(result, expected, atol=1e-7)

    def test_cosine_similarities_4(self):
        # Row pointing in the opposite direction gives -1.0
        vector_1 = np.array([1, 2, 3])
        vectors_all = [np.array([-1, -2, -3]), np.array([1, 2, 3])]
        result = np.asarray(VectorUtil.cosine_similarities(vector_1, vectors_all), dtype=float)
        expected = np.array([-1.0, 1.0])
        np.testing.assert_allclose(result, expected, atol=1e-7)

    def test_cosine_similarities_5(self):
        # Cosine similarity depends only on direction, so scaling a row does not change its score
        vector_1 = np.array([1, 2, 3])
        vectors_all = [np.array([4, 5, 6]), np.array([40, 50, 60])]
        result = np.asarray(VectorUtil.cosine_similarities(vector_1, vectors_all), dtype=float)
        self.assertAlmostEqual(result[0], 0.9746318461970762, places=7)
        self.assertAlmostEqual(result[1], 0.9746318461970762, places=7)

import numpy as np

class AgentTest_n_similarity(unittest.TestCase):

    def test_n_similarity_1(self):
        # Docstring example: [[1,2,3],[4,5,6]] vs [[7,8,9],[10,11,12]] -> 0.9897287473881233
        vector_list1 = [np.array([1, 2, 3]), np.array([4, 5, 6])]
        vector_list2 = [np.array([7, 8, 9]), np.array([10, 11, 12])]
        result = float(VectorUtil.n_similarity(vector_list1, vector_list2))
        self.assertAlmostEqual(result, 0.9897287473881233, places=7)

    def test_n_similarity_2(self):
        # Identical sets of vectors have cosine similarity 1.0
        vector_list1 = [np.array([1, 2, 3]), np.array([4, 5, 6])]
        vector_list2 = [np.array([1, 2, 3]), np.array([4, 5, 6])]
        result = float(VectorUtil.n_similarity(vector_list1, vector_list2))
        self.assertAlmostEqual(result, 1.0, places=7)

    def test_n_similarity_3(self):
        # Sets pointing in orthogonal directions have cosine similarity 0.0
        vector_list1 = [np.array([1, 0]), np.array([2, 0])]
        vector_list2 = [np.array([0, 1]), np.array([0, 3])]
        result = float(VectorUtil.n_similarity(vector_list1, vector_list2))
        self.assertAlmostEqual(result, 0.0, places=7)

    def test_n_similarity_4(self):
        # Sets pointing in opposite directions have cosine similarity -1.0
        vector_list1 = [np.array([1, 2, 3]), np.array([2, 4, 6])]
        vector_list2 = [np.array([-1, -2, -3]), np.array([-4, -5, -6])]
        result = float(VectorUtil.n_similarity(vector_list1, vector_list2))
        self.assertAlmostEqual(result, -1.0, places=7)

    def test_n_similarity_5(self):
        # With one vector in each list, n_similarity reduces to the cosine similarity
        # of those two vectors, as computed by similarity: [1, 1] vs [1, 0] -> 0.7071067811865475
        vector_list1 = [np.array([1, 1])]
        vector_list2 = [np.array([1, 0])]
        result = float(VectorUtil.n_similarity(vector_list1, vector_list2))
        self.assertAlmostEqual(result, 0.7071067811865475, places=7)

import math

import unittest

import numpy as np

class AgentTest_compute_idf_weight_dict(unittest.TestCase):

    def test_compute_idf_weight_dict_1(self):
        # Docstring example: total_num=2, {'key1': 0.1, 'key2': 0.5}
        # -> {'key1': 1.0033021088637848, 'key2': 0.6931471805599453}
        num_dict = {'key1': 0.1, 'key2': 0.5}
        result = VectorUtil.compute_idf_weight_dict(2, num_dict)
        self.assertAlmostEqual(result['key1'], 1.0033021088637848, places=7)
        self.assertAlmostEqual(result['key2'], 0.6931471805599453, places=7)

    def test_compute_idf_weight_dict_2(self):
        # Result is a dict with the same keys as number_dict; an empty input gives an empty dict
        num_dict = {'a': 1, 'b': 2, 'c': 3}
        result = VectorUtil.compute_idf_weight_dict(5, num_dict)
        self.assertIsInstance(result, dict)
        self.assertEqual(set(result.keys()), {'a', 'b', 'c'})
        empty_result = VectorUtil.compute_idf_weight_dict(5, {})
        self.assertIsInstance(empty_result, dict)
        self.assertEqual(len(empty_result), 0)

    def test_compute_idf_weight_dict_3(self):
        # A count of 0 gives log((total_num + 1) / (0 + 1)) = log(total_num + 1)
        total_num = 9
        result = VectorUtil.compute_idf_weight_dict(total_num, {'word': 0})
        self.assertAlmostEqual(result['word'], math.log(10), places=7)

    def test_compute_idf_weight_dict_4(self):
        # When count equals total_num, the weight is log((n + 1) / (n + 1)) = log(1) = 0
        result = VectorUtil.compute_idf_weight_dict(4, {'term': 4})
        self.assertAlmostEqual(result['term'], 0.0, places=7)

    def test_compute_idf_weight_dict_5(self):
        # Weights follow log((total_num + 1) / (count + 1)); a larger count gives a smaller weight
        total_num = 10
        num_dict = {'rare': 1, 'common': 5}
        result = VectorUtil.compute_idf_weight_dict(total_num, num_dict)
        self.assertAlmostEqual(result['rare'], math.log(11 / 2), places=7)
        self.assertAlmostEqual(result['common'], math.log(11 / 6), places=7)
        self.assertGreater(result['rare'], result['common'])