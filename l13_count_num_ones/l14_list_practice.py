# ============================================================
#  Lesson 14: List Practice for Sagar!
# ============================================================
#
#  PYTHON SYNTAX CHEAT SHEET (look here anytime you forget!)
#  ------------------------------------------------------------
#  1. Making a variable (a box to remember a number):
#       count = 0
#       total = 0
#
#  2. Looping through every item in a list:
#       for num in nums:
#           ...   (indented 4 spaces!)
#
#  3. Checking a condition:
#       if num == 1:
#           ...   (indented 4 more spaces!)
#
#     Comparison signs:
#       ==   equal to            (use TWO equals signs in an if!)
#       !=   not equal to
#       >    greater than
#       <    less than
#       >=   greater than or equal to
#       <=   less than or equal to
#
#  4. Remainder / checking for even numbers with %:
#       num % 2 == 0   is True when num is even!
#       Examples:
#         6 % 2 is 0   (6 divided by 2 has remainder 0 -> even!)
#         7 % 2 is 1   (7 divided by 2 has remainder 1 -> odd!)
#
#  5. Updating a variable:
#       count = count + 1       (add 1 to count)
#       total = total + num     (add num to total)
#
#  6. Returning your final answer:
#       return count
#
#  7. Two tiny rules Python LOVES:
#       - Put a colon  :  at the end of def, for, and if lines.
#       - Indent the lines inside them (usually 4 spaces).
# ============================================================


def count_target(nums: list[int], target: int) -> int:
    """Return how many times target appears in nums.

    Example:
        count_target([1, 2, 1, 3, 1], 1) -> 3
        count_target([7, 7, 7], 7) -> 3

    Hint: This is just like count_num_ones, except instead of
    checking `num == 1`, you check against `target`!
    """
    # Delete the line below and write your code here!
    # (Remember: start a counter, loop, check, return.)
    count = 0
    for i in nums:
        if i == target :
            count = count + 1
    return count


    


def count_even_numbers(nums: list[int]) -> int:
    """Return how many even numbers are in nums.

    Even numbers divide by 2 with remainder 0 (using %).
    Examples:
        4 % 2 == 0   (4 is even!)
        5 % 2 == 1   (5 is odd!)
        0 % 2 == 0   (0 is even!)

    Example:
        count_even_numbers([1, 2, 3, 4, 5, 6]) -> 3
    """
    # Delete the line below and write your code here!
    # (Hint: inside your loop, check `if num % 2 == 0:`.)
    count=0
    for i in nums :
        if i % 2 == 0:
            count = count + 1
    return count



def sum_positives(nums: list[int]) -> int:
    """Return the sum of all numbers in nums that are greater than 0.

    Example:
        sum_positives([-1, 4, -3, 6, 0]) -> 10
        sum_positives([-5, -2, 0]) -> 0

    Hint: Start `total = 0`. Whenever `num > 0`, do `total = total + num`.
    """
    # Delete the line below and write your code here!
    # (Remember to return `total` after the loop finishes.)
    count=0
    for i in nums:
        if i > 0:
            count=count+i
    return count



def find_biggest(nums: list[int]) -> int:
    """Boss Level! Return the biggest number in a non-empty list (no max()!).

    Example:
        find_biggest([1, 9, 3, 7]) -> 9
        find_biggest([-10, -3, -25, -7]) -> -3

    Hint: Start with `biggest = nums[0]` (the very first item in the list --
    that way it even works when all the numbers are negative!).
    Then loop through `nums`, and whenever you see a number bigger than
    `biggest`, update `biggest` to that number.
    """
    # Delete the line below and write your code here!
    # (Don't forget: no using max()!)
    big=nums[0]
    for i in nums:
        if i > big:
            big=i
    return big




def test_count_target() -> None:
    test_cases = [
        ([], 5, 0),
        ([1, 2, 1, 3, 1], 1, 3),
        ([7, 7, 7], 7, 3),
        ([2, 4, 6], 5, 0),
        ([0, -1, 0, 2], 0, 2),
        ([10, 1, 100, 10], 10, 2),
    ]

    for nums, target, expected in test_cases:
        actual = count_target(nums, target)
        assert (
            actual == expected
        ), f"Failed for nums={nums}, target={target}: expected {expected}, got {actual}"


def test_count_even_numbers() -> None:
    test_cases = [
        ([], 0),
        ([2, 4, 6], 3),
        ([1, 3, 5], 0),
        ([1, 2, 3, 4, 5, 6], 3),
        ([0, 7, 8, -2], 3),
        ([11, 13, 14], 1),
    ]

    for nums, expected in test_cases:
        actual = count_even_numbers(nums)
        assert (
            actual == expected
        ), f"Failed for {nums}: expected {expected}, got {actual}"


def test_sum_positives() -> None:
    test_cases = [
        ([], 0),
        ([1, 2, 3], 6),
        ([-5, -2, 0], 0),
        ([-1, 4, -3, 6, 0], 10),
        ([10], 10),
        ([5, -5, 5, -5], 10),
    ]

    for nums, expected in test_cases:
        actual = sum_positives(nums)
        assert (
            actual == expected
        ), f"Failed for {nums}: expected {expected}, got {actual}"


def test_find_biggest() -> None:
    test_cases = [
        ([5], 5),
        ([1, 9, 3, 7], 9),
        ([10, 2, 8, 4], 10),
        ([3, 3, 3], 3),
        ([-10, -3, -25, -7], -3),
        ([0, -1, 100, 99], 100),
    ]

    for nums, expected in test_cases:
        actual = find_biggest(nums)
        assert (
            actual == expected
        ), f"Failed for {nums}: expected {expected}, got {actual}"


if __name__ == "__main__":
    challenges = [
        ("Challenge 1: count_target", test_count_target),
        ("Challenge 2: count_even_numbers", test_count_even_numbers),
        ("Challenge 3: sum_positives", test_sum_positives),
        ("Challenge 4 (Boss Level!): find_biggest", test_find_biggest),
    ]

    passed = 0
    for name, test_fn in challenges:
        try:
            test_fn()
        except NotImplementedError:
            print(f"[TODO] {name} — delete 'raise NotImplementedError' to start!")
        except AssertionError as err:
            print(f"[TRY AGAIN] {name} — {err}")
        except Exception as err:
            print(f"[ERROR] {name} — {type(err).__name__}: {err}")
        else:
            print(f"[PASS] {name} — Awesome job!")
            passed += 1

    print()
    print(f"Scoreboard: {passed} / {len(challenges)} challenges complete")
    if passed == len(challenges):
        print("WOOHOO!! You beat ALL 4 challenges, including Boss Level!")
