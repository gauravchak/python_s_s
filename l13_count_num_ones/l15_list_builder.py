# ============================================================
#  Lesson 15: List Builder for Sagar!
# ============================================================
#
#  NEW PYTHON CHEAT SHEET (look here anytime you forget!)
#  ------------------------------------------------------------
#  1. Making an empty list (like an empty backpack):
#       result = []
#
#  2. Putting a new item at the end of a list with .append():
#       bag = []
#       bag.append(5)
#       bag.append(9)
#       # Now bag is [5, 9]!
#
#  3. Multiplying a number uses * (the star key):
#       num * 2      (doubles num)
#
#  4. Choosing between TWO paths with if / else:
#       if score >= 10:
#           ...   (runs when True)
#       else:
#           ...   (runs when False -- don't forget the colon :)
#
#  5. Don't forget your Lesson 14 superpower:
#       - Line up `return result` right underneath `for`
#         (OUTSIDE the loop, so it checks EVERY number first!).
# ============================================================


def double_all(nums: list[int]) -> list[int]:
    """Return a new list where every number in nums is multiplied by 2.

    Example:
        double_all([1, 2, 3]) -> [2, 4, 6]
        double_all([0, 5, 10]) -> [0, 10, 20]

    Hint: Start `result = []`, loop through `nums`,
    append `i * 2` to `result`, and return `result`!
    """
    # Delete the line below and write your code here!
    # (Remember: make an empty list, loop, append, return!)
    result = []
    for i in nums:
        result.append(i * 2)

    return result


def keep_evens(nums: list[int]) -> list[int]:
    """Return a new list with ONLY the even numbers from nums.

    Example:
        keep_evens([1, 2, 3, 4, 5, 6]) -> [2, 4, 6]
        keep_evens([1, 3, 5]) -> []

    Hint: Remember `i % 2 == 0` from Lesson 14!
    Only `.append(i)` when `i` is even.
    """
    # Delete the line below and write your code here!
    # (Remember: `return result` lines up with `for`!)
    result = []
    for i in nums:
        if i % 2 == 0:
            result.append(i)

    return result


def keep_bigger_than(nums: list[int], limit: int) -> list[int]:
    """Return a new list with ONLY the numbers strictly greater than limit.

    Example:
        keep_bigger_than([2, 8, 5, 10, 1], 5) -> [8, 10]
        keep_bigger_than([1, 2, 3], 10) -> []

    Hint: Loop through the list `nums`, check `if i > limit:`,
    and append `i` to `result`!
    """
    # Delete the line below and write your code here!
    # (Careful: loop through `nums`, not `limit`!)
    result = []
    for i in nums:
        if i > limit:
            result.append(i)
    return result


def replace_negatives_with_zero(nums: list[int]) -> list[int]:
    """Boss Level! Replace any negative number (< 0) with 0 in a new list.

    All other numbers stay the same (like keeping a game score from
    dropping below 0!).

    Example:
        replace_negatives_with_zero([3, -5, 0, -1, 7]) -> [3, 0, 0, 0, 7]

    Hint: Use `if / else:` inside your loop!
        If `i < 0`, append `0`.
        `else`, append `i`.
    """
    # Delete the line below and write your code here!
    # (Don't forget the colon `:` after `else`!)
    result = []
    for i in nums:
        if i < 0:
            result.append(0)
        else:
            result.append(i)
    return result


def test_double_all() -> None:
    test_cases = [
        ([], []),
        ([1, 2, 3], [2, 4, 6]),
        ([0, 5, 10], [0, 10, 20]),
        ([-3, 4, -1], [-6, 8, -2]),
        ([7], [14]),
    ]

    for nums, expected in test_cases:
        actual = double_all(nums)
        assert (
            actual == expected
        ), f"Failed for {nums}: expected {expected}, got {actual}"


def test_keep_evens() -> None:
    test_cases = [
        ([], []),
        ([1, 2, 3, 4, 5, 6], [2, 4, 6]),
        ([1, 3, 5], []),
        ([2, 4, 8], [2, 4, 8]),
        ([0, 7, -2, 9, 10], [0, -2, 10]),
    ]

    for nums, expected in test_cases:
        actual = keep_evens(nums)
        assert (
            actual == expected
        ), f"Failed for {nums}: expected {expected}, got {actual}"


def test_keep_bigger_than() -> None:
    test_cases = [
        ([], 5, []),
        ([2, 8, 5, 10, 1], 5, [8, 10]),
        ([1, 2, 3], 10, []),
        ([10, 20, 30], 5, [10, 20, 30]),
        ([-5, 0, 3, -1], -2, [0, 3, -1]),
    ]

    for nums, limit, expected in test_cases:
        actual = keep_bigger_than(nums, limit)
        assert (
            actual == expected
        ), f"Failed for nums={nums}, limit={limit}: expected {expected}, got {actual}"


def test_replace_negatives_with_zero() -> None:
    test_cases = [
        ([], []),
        ([3, -5, 0, -1, 7], [3, 0, 0, 0, 7]),
        ([1, 2, 3], [1, 2, 3]),
        ([-1, -2, -3], [0, 0, 0]),
        ([0, -100, 50], [0, 0, 50]),
    ]

    for nums, expected in test_cases:
        actual = replace_negatives_with_zero(nums)
        assert (
            actual == expected
        ), f"Failed for {nums}: expected {expected}, got {actual}"


if __name__ == "__main__":
    challenges = [
        ("Challenge 1: double_all", test_double_all),
        ("Challenge 2: keep_evens", test_keep_evens),
        ("Challenge 3: keep_bigger_than", test_keep_bigger_than),
        (
            "Challenge 4 (Boss Level!): replace_negatives_with_zero",
            test_replace_negatives_with_zero,
        ),
    ]

    passed = 0
    for name, test_fn in challenges:
        try:
            test_fn()
        except NotImplementedError:
            print(
                f"[TODO] {name} — delete 'raise NotImplementedError' to start!"
            )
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
        print(
            "WOOHOO!! You beat ALL 4 List Builder challenges, including Boss Level!"
        )
