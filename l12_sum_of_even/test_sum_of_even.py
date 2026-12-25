import unittest


def find_sum_of_even(nums: list[int]) -> int:
    # given a list if numbers nums return sum of
    # numbers that are even in it and 0 if nothing
    # is even.
    total = 0
    for i in range(len(nums)):
        if nums[i] % 2 == 0:
            total += nums[i]
    return total


class TestFindSumOfEven(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(find_sum_of_even([]), 0)

    def test_single_even(self):
        self.assertEqual(find_sum_of_even([4]), 4)
        self.assertEqual(find_sum_of_even([0]), 0)
        self.assertEqual(find_sum_of_even([-6]), -6)

    def test_single_odd(self):
        self.assertEqual(find_sum_of_even([7]), 0)
        self.assertEqual(find_sum_of_even([-3]), 0)

    def test_mixed_positive_numbers(self):
        self.assertEqual(find_sum_of_even([1, 2, 3, 4, 5, 6]), 12)

    def test_all_even_numbers(self):
        self.assertEqual(find_sum_of_even([2, 4, 6, 8]), 20)

    def test_all_odd_numbers(self):
        self.assertEqual(find_sum_of_even([1, 3, 5, 7, 9]), 0)

    def test_negative_numbers(self):
        self.assertEqual(find_sum_of_even([-4, -3, -2, -1]), -6)

    def test_mixed_positive_negative_and_zero(self):
        self.assertEqual(find_sum_of_even([-10, -5, 0, 3, 4, 6]), 0)

    def test_duplicate_numbers(self):
        self.assertEqual(find_sum_of_even([2, 2, 2, 3, 3]), 6)

    def test_zeros(self):
        self.assertEqual(find_sum_of_even([0, 0, 0]), 0)
        self.assertEqual(find_sum_of_even([0, 1, 2]), 2)

    def test_large_numbers(self):
        self.assertEqual(
            find_sum_of_even([10**12, 10**12 + 1, -(10**12), 2]), 2
        )

    def test_does_not_mutate_input(self):
        nums = [1, 2, 3, 4]
        find_sum_of_even(nums)
        self.assertEqual(nums, [1, 2, 3, 4])


if __name__ == "__main__":
    unittest.main()
