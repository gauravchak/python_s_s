def count_num_ones(nums: list[int]) -> int:
    """Return the number of times 1 appears in the given list of integers."""
    count=0
    for i  in nums:
        if i==1:
            count=count+1
    return count



def test_count_num_ones() -> None:
    test_cases = [
        ([], 0),
        ([1], 1),
        ([0], 0),
        ([1, 1, 1, 1], 4),
        ([0, 2, 3, 4, 5], 0),
        ([1, 2, 1, 3, 1], 3),
        ([0, 1, 0, 1, 1, 0], 3),
        ([-1, 1, 11, 10, 21, 1], 2),
    ]

    for nums, expected in test_cases:
        actual = count_num_ones(nums)
        assert (
            actual == expected
        ), f"Failed for {nums}: expected {expected}, got {actual}"


if __name__ == "__main__":
    test_count_num_ones()
    print("All tests passed!")
