import random
from typing import Optional
from .list_categories import list_categories


def process_category(category: Optional[str] = None):
    if category is not None:
        return category
    return random.choice(list_categories())
