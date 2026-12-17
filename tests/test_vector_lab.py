import unittest

from vector_lab.search import top_k_vectors


class TestVectorSearch(unittest.TestCase):
    def test_top_k_ranks_closest_vector_first(self):
        corpus = [("d1", [1.0, 0.0]), ("d2", [0.8, 0.6]), ("d3", [0.0, 1.0])]
        top = top_k_vectors([1.0, 0.1], corpus, k=2)
        self.assertEqual([d for d, _ in top], ["d1", "d2"])


if __name__ == "__main__":
    unittest.main()
