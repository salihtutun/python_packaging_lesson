"""Functions from Labs 1-7: loops, conditionals, lists and dictionaries."""

# A short stop-word list (the Lab 3 list was longer; pass your own if you like)
STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for", "from",
    "has", "he", "her", "his", "i", "in", "is", "it", "its", "me", "my",
    "not", "o", "of", "on", "or", "our", "she", "so", "that", "the",
    "their", "they", "this", "to", "was", "we", "where", "with", "you",
}


def is_prime(x):
    """Return True if x is a prime number (Lab 1: Checking Primes).

    >>> is_prime(7)
    True
    >>> is_prime(35)
    False
    """
    if x < 2:
        return False
    # Only need to check divisors up to the square root of x
    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0:
            return False
    return True


def centered_average(nums):
    """Mean of a list, ignoring ONE smallest and ONE largest value (Lab 5).

    >>> centered_average([1, 2, 3, 4, 100])
    3.0
    """
    if len(nums) < 3:
        raise ValueError("need at least 3 numbers")
    sorted_nums = sorted(nums)
    middle = sorted_nums[1:-1]
    return sum(middle) / len(middle)


def has22(int_list):
    """Return True if the list contains a 2 next to a 2 (Lab 5).

    >>> has22([1, 2, 2])
    True
    >>> has22([2, 1, 2])
    False
    """
    for i in range(len(int_list) - 1):
        if int_list[i] == 2 and int_list[i + 1] == 2:
            return True
    return False


def count_stop_words(text, stop_words=None):
    """Count how often each stop word appears in text (Lab 3).

    Returns a dictionary {word: count}.

    >>> count_stop_words("O Captain! my Captain! our fearful trip is done")
    {'o': 1, 'my': 1, 'our': 1, 'is': 1}
    """
    if stop_words is None:
        stop_words = STOP_WORDS
    for p in "!,;.?:":
        text = text.replace(p, "")
    counts = {}
    for word in text.lower().split():
        if word in stop_words:
            counts[word] = counts.get(word, 0) + 1
    return counts
