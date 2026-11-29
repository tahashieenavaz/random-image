import random
from typing import Optional
from functools import cache


@cache
def list_categories():
    pass


def process_category(category: Optional[str] = None):
    if category is not None:
        return category
    return random.choice(list_categories())


def random_image(category: Optional[str] = None):
    category = process_category(category)
