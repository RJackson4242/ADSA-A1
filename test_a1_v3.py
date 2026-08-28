import unittest

from a1 import add, sub, karatsuba, divide

class TestA1Arithmetic(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(add([1, 2, 3], [4, 5, 6], 10), [5, 7, 9])
        self.assertEqual(add([1], [1], 2), [1, 0])

    def test_addition_zeros(self):
        self.assertEqual(add([0], [0], 10), [0])
        self.assertEqual(add([0], [0], 2), [0])
        self.assertEqual(add([1, 2, 3], [0], 10), [1, 2, 3])
        self.assertEqual(add([0], [1, 2, 3], 10), [1, 2, 3])

    def test_addition_carries(self):
        self.assertEqual(add([9, 9, 9], [1], 10), [1, 0, 0, 0])
        self.assertEqual(add([1, 1, 1], [1], 2), [1, 0, 0, 0])

    def test_addition_different_lengths(self):
        self.assertEqual(add([1, 2, 3, 4, 5], [9], 10), [1, 2, 3, 5, 4])
        self.assertEqual(add([9], [1, 2, 3, 4, 5], 10), [1, 2, 3, 5, 4])

    def test_subtraction(self):
        self.assertEqual(sub([4, 5, 6], [1, 2, 3], 10), [3, 3, 3])
        self.assertEqual(sub([1, 0], [1], 2), [1])

    def test_subtraction_zero(self):
        self.assertEqual(sub([1, 2, 3], [1, 2, 3], 10), [0])
        self.assertEqual(sub([0], [0], 10), [0])

    def test_subtraction_borrows(self):
        self.assertEqual(sub([1, 0, 0, 0], [1], 10), [9, 9, 9])
        self.assertEqual(sub([1, 0, 0, 0], [1], 2), [1, 1, 1])

    def test_karatsuba(self):
        self.assertEqual(karatsuba([1, 2], [1, 2], 10), [1, 4, 4])
        self.assertEqual(karatsuba([1, 1], [1, 1], 2), [1, 0, 0, 1])

    def test_karatsuba_zero(self):
        self.assertEqual(karatsuba([1, 2, 3], [0], 10), [0])
        self.assertEqual(karatsuba([0], [1, 2, 3], 10), [0])
        self.assertEqual(karatsuba([0], [0], 10), [0])

    def test_karatsuba_different_lengths(self):
        a = [1, 2, 3, 4, 5, 6, 7, 8]
        b = [8, 7, 6]
        expected = [1, 0, 8, 1, 4, 8, 1, 3, 9, 2, 8]
        self.assertEqual(karatsuba(a, b, 10), expected)

    def test_division(self):
        q, r = divide([1, 0, 0], [5], 10)
        self.assertEqual(q, [2, 0])
        self.assertEqual(r, [0])

    def test_division_remainder(self):
        q, r = divide([1, 2, 3], [1, 0], 10)
        self.assertEqual(q, [1, 2])
        self.assertEqual(r, [3])

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide([1, 2, 3], [0], 10)
        q, r = divide([0], [1, 2, 3], 10)
        self.assertEqual(q, [0])
        self.assertEqual(r, [0])

    def test_division_equal_0(self):
        q, r = divide([5], [1, 0], 10)
        self.assertEqual(q, [0])
        self.assertEqual(r, [5])

if __name__ == '__main__':
    unittest.main()
