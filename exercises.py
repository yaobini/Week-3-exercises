"""Week 3 exercises: Data structures.

Complete each function below. Remove the `raise NotImplementedError`
line and write your code. Run the tests with:  python -m pytest
"""


import string
def add_item(cart, name, price, qty=1):
    """Add an item to the shopping cart and return the cart.

    The cart maps an item name to {"price": float, "qty": int}.
    If the item is already in the cart, only its quantity increases
    (the price already stored is kept).

    Example: add_item({}, "milk", 2.5) -> {"milk": {"price": 2.5, "qty": 1}}
    """
    """Add an item and keep its original price if it is already in the cart."""
    if name in cart:
        cart[name]["qty"] += qty
    else:
        cart[name] = {"price": price, "qty": qty}

    return cart


def remove_item(cart, name):
    """Remove an item from the cart and return the cart.

    If the item is not in the cart, do nothing (no error).

    Example: remove_item({"milk": {"price": 2.5, "qty": 1}}, "milk") -> {}
    """
   
    """Remove an item if it exists and return the cart."""
    cart.pop(name, None)
    return cart


def cart_total(cart):
    """Return the total cost of the cart, rounded to 2 decimals.

    Example: cart_total({"milk": {"price": 2.5, "qty": 2}}) -> 5.0
    """

    """Return the total cost rounded to two decimal places."""
    total = 0.0

    for item in cart.values():
        total += item["price"] * item["qty"]

    return round(total, 2)


def word_frequencies(text):
    """Return a dictionary counting how often each word appears in text.

    Matching is case-insensitive and basic punctuation is ignored,
    so "Hello," and "hello" count as the same word.

    Example: word_frequencies("the cat and the dog") -> {"the": 2, "cat": 1, "and": 1, "dog": 1}
    """

    """Count words regardless of capitalization and basic punctuation."""
    punctuation_to_spaces = str.maketrans(
        {character: " " for character in string.punctuation}
    )
    words = text.lower().translate(punctuation_to_spaces).split()
    counts = {}

    for word in words:
        counts[word] = counts.get(word, 0) + 1

    return counts


def average_scores(records):
    """Return a dictionary mapping each student's name to their average score.

    Records look like {"name": "Ana", "scores": [80, 90]}. A student
    with no scores gets an average of 0.0.

    Example: average_scores([{"name": "Ana", "scores": [80, 100]}]) -> {"Ana": 90.0}
    """
    """Return each student's average score."""
    averages = {}

    for record in records:
        name = record["name"]
        scores = record["scores"]

        if scores:
            averages[name] = sum(scores) / len(scores)
        else:
            averages[name] = 0.0

    return averages


def top_student(records):
    """Return the name of the student with the highest average score.

    Return None if there are no records.

    Example: top_student([{"name": "Ana", "scores": [80]},
                          {"name": "Ben", "scores": [95]}]) -> "Ben"
    """

    """Return the name of the student with the highest average."""
    averages = average_scores(records)
    return max(averages, key=averages.get, default=None)


def remove_duplicates(items):
    """Return a list with duplicates removed, keeping the original order.

    Example: remove_duplicates([1, 2, 2, 3, 1]) -> [1, 2, 3]
    """

    """Keep the first occurrence of each item in its original order."""
    unique_items = []

    for item in items:
        if item not in unique_items:
            unique_items.append(item)

    return unique_items


def common_items(a, b):
    """Return the set of items that appear in both lists a and b.

    Example: common_items([1, 2, 3], [2, 3, 4]) -> {2, 3}
    """
    """Return a set of items shared by both lists."""
    return set(a) & set(b)