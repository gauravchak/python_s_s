# ============================================================
#  Lesson 16: Word & Letter Puzzles for Sagar!
# ============================================================
#
#  NEW PYTHON CHEAT SHEET (look here anytime you forget!)
#  ------------------------------------------------------------
#  1. Looping through letters in a string works JUST like a list:
#       for letter in word:
#           ...
#
#  2. Checking if a letter is inside a group of letters with `in`:
#       if letter in "aeiou":
#           ...   (True if letter is a, e, i, o, or u!)
#
#  3. Making an empty string (empty word):
#       result = ""
#
#  4. Gluing strings together with `+`:
#       - At the BACK:   result = result + letter
#           "ca" + "t"  ->  "cat"
#       - At the FRONT:  result = letter + result
#           "t" + "ac"  ->  "tac"   (this reverses a word!)
#
#  5. Booleans (yes/no answers in Python):
#       True   (capital T, NO quotes!)
#       False  (capital F, NO quotes!)
#
#  6. Calling a function you already wrote:
#       backwards = reverse_word(word)
# ============================================================


def count_vowels(word: str) -> int:
    """Return how many vowels ("a", "e", "i", "o", "u") are in lowercase word.

    Examples:
        count_vowels("sagar") -> 2
        count_vowels("python") -> 1

    Hint: Start `count = 0`, loop `for letter in word:`,
    check `if letter in "aeiou":`, add 1 to `count`, and return `count`.
    """
    # Delete the line below and write your code here!
    # (Remember: `return count` lines up with `for`!)
    count = 0
    for letter in word:
        if letter in "aeiou":
            count = count + 1
    return count


def secret_star_code(word: str) -> str:
    """Replace every vowel in lowercase word with "*" to make a secret code!

    All other letters stay the same.

    Examples:
        secret_star_code("sagar") -> "s*g*r"
        secret_star_code("hello") -> "h*ll*"

    Hint: Start `result = ""`, loop through `word`, and use `if / else:`:
        if letter in "aeiou":  ->  result = result + "*"
        else:                  ->  result = result + letter
    """
    # Delete the line below and write your code here!
    # (Don't forget the colon `:` after `else`!)
    result = ""
    for letter in word:
        if letter in "aeiou":
            result = result + "*"
        else:
            result = result + letter
    return result


def reverse_word(word: str) -> str:
    """Return word spelled backwards using a for loop (no [::-1] shortcut!).

    Examples:
        reverse_word("cat") -> "tac"
        reverse_word("sagar") -> "ragas"

    Hint: Start `result = ""`. Inside `for letter in word:`,
    glue each new letter onto the FRONT:  `result = letter + result`!
    """
    # Delete the line below and write your code here!
    # (Think: front vs back -- `letter + result` flips the order!)
    result = ""
    for letter in word:
        result = letter + result
    return result


def is_palindrome(word: str) -> bool:
    """Boss Level! Return True if word reads the same forwards and backwards.

    Words like "racecar" and "madam" are called palindromes!

    Examples:
        is_palindrome("racecar") -> True
        is_palindrome("sagar") -> False

    Hint: You can reuse your own `reverse_word(word)` function!
        Save `backwards = reverse_word(word)`.
        Then check `if word == backwards:` -> return True, else -> return False!
        (Remember capital `T` and `F`, with NO quotes!)
    """
    # Delete the line below and write your code here!
    # (You got this, Boss Level!)

    backwards = reverse_word(word)
    if word == backwards:
        return True
    else:
        return False


def test_count_vowels() -> None:
    test_cases = [
        ("", 0),
        ("sagar", 2),
        ("python", 1),
        ("aeiou", 5),
        ("rhythm", 0),
        ("banana", 3),
    ]

    for word, expected in test_cases:
        actual = count_vowels(word)
        assert (
            actual == expected
        ), f"Failed for {word!r}: expected {expected}, got {actual}"


def test_secret_star_code() -> None:
    test_cases = [
        ("", ""),
        ("sagar", "s*g*r"),
        ("hello", "h*ll*"),
        ("python", "pyth*n"),
        ("aeiou", "*****"),
        ("sky", "sky"),
    ]

    for word, expected in test_cases:
        actual = secret_star_code(word)
        assert (
            actual == expected
        ), f"Failed for {word!r}: expected {expected!r}, got {actual!r}"


def test_reverse_word() -> None:
    test_cases = [
        ("", ""),
        ("a", "a"),
        ("cat", "tac"),
        ("sagar", "ragas"),
        ("python", "nohtyp"),
        ("racecar", "racecar"),
    ]

    for word, expected in test_cases:
        actual = reverse_word(word)
        assert (
            actual == expected
        ), f"Failed for {word!r}: expected {expected!r}, got {actual!r}"


def test_is_palindrome() -> None:
    test_cases = [
        ("", True),
        ("a", True),
        ("racecar", True),
        ("madam", True),
        ("mom", True),
        ("sagar", False),
        ("python", False),
        ("hello", False),
    ]

    for word, expected in test_cases:
        actual = is_palindrome(word)
        assert (
            actual == expected
        ), f"Failed for {word!r}: expected {expected}, got {actual}"


if __name__ == "__main__":
    challenges = [
        ("Challenge 1: count_vowels", test_count_vowels),
        ("Challenge 2: secret_star_code", test_secret_star_code),
        ("Challenge 3: reverse_word", test_reverse_word),
        ("Challenge 4 (Boss Level!): is_palindrome", test_is_palindrome),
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
            "WOOHOO!! You beat ALL 4 Word & Letter Puzzles, including Boss Level!"
        )
